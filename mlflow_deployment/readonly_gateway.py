import os
import posixpath
import re
import sqlite3
import threading
from contextlib import asynccontextmanager
from io import BytesIO
from pathlib import Path
from urllib.parse import unquote, urlparse

import httpx
from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse

UPSTREAM_URL = os.getenv("MLFLOW_INTERNAL_URL", "http://127.0.0.1:5005").rstrip("/")
EMBEDDED_WSGI = os.getenv("MLFLOW_EMBEDDED_WSGI", "0") == "1"
RUNTIME_DB = Path(os.getenv("MLFLOW_RUNTIME_DB", "/tmp/mlflow-runtime.db"))
EXPECTED_RUNS = 6

# Allowed HTTP methods in fail-closed read-only mode
ALLOWED_METHODS = {"GET", "HEAD", "POST"}

# Explicit allowlist of exact read-only POST endpoints used by MLflow 3.19.0 UI
ALLOWED_POST_PATHS = {
    "/ajax-api/2.0/mlflow/experiments/search",
    "/ajax-api/2.0/mlflow/experiments/search-datasets",
    "/ajax-api/2.0/mlflow/runs/search",
    "/ajax-api/2.0/mlflow/logged-models/search",
    "/ajax-api/2.0/mlflow/traces/search",
    "/ajax-api/2.0/mlflow/metrics/get-history-bulk-interval",
    "/ajax-api/2.0/mlflow/metrics/get-history-bulk",
    "/ajax-api/2.0/mlflow/registered-models/get-latest-versions",
    "/ajax-api/3.0/mlflow/datasets/search",
    "/api/2.0/mlflow/experiments/search",
    "/api/2.0/mlflow/runs/search",
    "/api/2.0/mlflow/logged-models/search",
    "/api/2.0/mlflow/metrics/get-history-bulk-interval",
    "/api/2.0/mlflow/registered-models/get-latest-versions",
    "/graphql",
}

# Explicit allowlist of GET API routes (never matches write or artifact download endpoints)
ALLOWED_GET_API_PATHS = {
    "/health",
    "/version",
    "/ajax-api/2.0/mlflow/experiments/get",
    "/ajax-api/2.0/mlflow/experiments/get-by-name",
    "/ajax-api/2.0/mlflow/experiments/search",
    "/ajax-api/2.0/mlflow/runs/get",
    "/ajax-api/2.0/mlflow/metrics/get-history",
    "/ajax-api/2.0/mlflow/metrics/get-history-bulk",
    "/ajax-api/2.0/mlflow/metrics/get-history-bulk-interval",
    "/ajax-api/2.0/mlflow/registered-models/search",
    "/ajax-api/2.0/mlflow/registered-models/get",
    "/ajax-api/2.0/mlflow/registered-models/get-latest-versions",
    "/ajax-api/2.0/mlflow/registered-models/alias",
    "/ajax-api/2.0/mlflow/model-versions/search",
    "/ajax-api/2.0/mlflow/model-versions/get",
    "/ajax-api/2.0/mlflow/logged-models/search",
    "/ajax-api/2.0/mlflow/traces",
    "/ajax-api/2.0/mlflow/traces/get",
    "/ajax-api/2.0/mlflow/unified-traces",
    "/ajax-api/2.0/mlflow/server-info",
    "/ajax-api/2.0/mlflow/ui-telemetry",
    "/ajax-api/3.0/mlflow/server-info",
    "/ajax-api/3.0/mlflow/ui-telemetry",
    "/ajax-api/3.0/mlflow/workspaces",
    "/ajax-api/3.0/mlflow/datasets/search",
    "/api/2.0/mlflow/experiments/get",
    "/api/2.0/mlflow/experiments/get-by-name",
    "/api/2.0/mlflow/experiments/search",
    "/api/2.0/mlflow/runs/get",
    "/api/2.0/mlflow/metrics/get-history",
    "/api/2.0/mlflow/metrics/get-history-bulk-interval",
    "/api/2.0/mlflow/registered-models/search",
    "/api/2.0/mlflow/registered-models/get",
    "/api/2.0/mlflow/model-versions/search",
    "/api/2.0/mlflow/model-versions/get",
    "/api/3.0/mlflow/server-info",
}

# Explicit blocklist substrings (defense in depth against artifact / secret / admin routes)
BLOCKED_SUBSTRINGS = (
    "/artifacts",
    "get-artifact",
    "upload-artifact",
    "presigned",
    "mlflow-artifacts",
    "/gateway/",
    "/webhooks",
    "/secrets",
    "/create",
    "/delete",
    "/update",
    "/restore",
    "/log-",
    "/set-tag",
    "/rename",
    "/transition-stage",
    "/prompt-optimization",
    "/scorers",
    "/review-queues",
    "/demo/",
)

GRAPHQL_MUTATION_RE = re.compile(r"\bmutation\b", re.IGNORECASE)
SAFE_UI_ROOTS = ("/", "/favicon.ico", "/manifest.json")
SAFE_UI_PREFIXES = ("/static-files/", "/assets/", "/experiments", "/models", "/prompts", "/compare-experiments")

HOP_BY_HOP_HEADERS = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "host",
    "content-length",
}


def normalize_and_validate_path(raw_path: str) -> str | None:
    decoded = unquote(raw_path)
    if "\x00" in decoded or "\\" in decoded or ".." in decoded.split("/"):
        return None
    norm = posixpath.normpath("/" + decoded.lstrip("/"))
    if raw_path.endswith("/") and norm != "/":
        norm += "/"
    return norm


def is_blocked_path(norm_path: str) -> bool:
    lower = norm_path.lower()
    return any(tok in lower for tok in BLOCKED_SUBSTRINGS)


def is_allowed_get(norm_path: str) -> bool:
    if is_blocked_path(norm_path):
        return False
    if norm_path in ALLOWED_GET_API_PATHS:
        return True
    if norm_path in SAFE_UI_ROOTS:
        return True
    if any(norm_path == p.rstrip("/") or norm_path.startswith(p) for p in SAFE_UI_PREFIXES):
        return True
    if re.fullmatch(r"/(?:ajax-)?api/2\.0/mlflow/logged-models/[a-zA-Z0-9_-]+", norm_path):
        return True
    return False


def forbidden_response(reason: str) -> JSONResponse:
    return JSONResponse(
        status_code=403,
        content={"error_code": "PERMISSION_DENIED", "detail": reason},
    )


def _call_flask_wsgi(flask_app, method: str, path: str, query_string: bytes, headers: dict[str, str], body: bytes):
    """Execute Flask WSGI app synchronously after fail-closed ASGI validation."""
    environ = {
        "REQUEST_METHOD": method,
        "SCRIPT_NAME": "",
        "PATH_INFO": path,
        "QUERY_STRING": query_string.decode("latin-1"),
        "SERVER_NAME": "127.0.0.1",
        "SERVER_PORT": "5001",
        "SERVER_PROTOCOL": "HTTP/1.1",
        "wsgi.version": (1, 0),
        "wsgi.url_scheme": "http",
        "wsgi.input": BytesIO(body),
        "wsgi.errors": BytesIO(),
        "wsgi.multithread": True,
        "wsgi.multiprocess": False,
        "wsgi.run_once": False,
        "CONTENT_LENGTH": str(len(body)),
        "HTTP_HOST": "127.0.0.1:5001",
    }
    for k, v in headers.items():
        kl = k.lower()
        if kl == "content-type":
            environ["CONTENT_TYPE"] = v
        elif kl not in {"host", "content-length", "origin", "referer"}:
            environ["HTTP_" + kl.upper().replace("-", "_")] = v
    if method == "POST":
        environ["HTTP_ORIGIN"] = "http://127.0.0.1:5001"

    captured = {}

    def start_response(status, response_headers, exc_info=None):
        captured["status"] = int(status.split(" ", 1)[0])
        captured["headers"] = response_headers

    chunks = flask_app(environ, start_response)
    try:
        content = b"".join(chunks)
    finally:
        if hasattr(chunks, "close"):
            chunks.close()

    resp_headers = {
        k: v for k, v in captured.get("headers", [])
        if k.lower() not in HOP_BY_HOP_HEADERS and k.lower() != "content-encoding"
    }
    resp_headers["X-TicketRouter-MLflow-Mode"] = "read-only"
    return Response(
        content=content,
        status_code=captured.get("status", 500),
        headers=resp_headers,
    )


def _warm_embedded_mlflow(app: FastAPI) -> None:
    """Load embedded MLflow Flask WSGI app in background so Uvicorn binds $PORT immediately."""
    try:
        db_uri = f"sqlite:///{RUNTIME_DB}"
        os.environ.setdefault("_MLFLOW_SERVER_FILE_STORE", db_uri)
        os.environ.setdefault("_MLFLOW_SERVER_REGISTRY_STORE", db_uri)
        os.environ.setdefault("_MLFLOW_SERVER_ARTIFACT_ROOT", "mlflow-artifacts:/")
        os.environ.setdefault("_MLFLOW_SERVER_SERVE_ARTIFACTS", "false")
        os.environ.setdefault("MLFLOW_SERVER_ENABLE_JOB_EXECUTION", "false")
        os.environ.setdefault("MLFLOW_DISABLE_TELEMETRY", "true")

        from mlflow.server import app as mlflow_flask_app
        from mlflow.server import handlers as mlflow_handlers
        from mlflow.server.handlers import build_server_info_payload

        mlflow_handlers._get_tracking_store()
        mlflow_handlers._get_model_registry_store()
        app.state.server_info_builder = build_server_info_payload
        app.state.embedded_flask = mlflow_flask_app
    except Exception as exc:
        app.state.embedded_error = str(exc)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.embedded_flask = None
    app.state.server_info_builder = None
    app.state.embedded_error = None
    app.state.http = None
    if EMBEDDED_WSGI:
        loader = threading.Thread(
            target=_warm_embedded_mlflow,
            args=(app,),
            name="mlflow-wsgi-loader",
            daemon=True,
        )
        loader.start()
        yield
    else:
        app.state.http = httpx.AsyncClient(
            base_url=UPSTREAM_URL,
            timeout=httpx.Timeout(30.0, connect=5.0),
            follow_redirects=False,
        )
        try:
            yield
        finally:
            await app.state.http.aclose()


app = FastAPI(
    title="TicketRouter Read-Only MLflow Gateway",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    lifespan=lifespan,
)


@app.get("/health")
@app.get("/healthz")
async def gateway_health():
    db_runs = 0
    db_ok = False
    try:
        uri = RUNTIME_DB.resolve().as_uri() + "?mode=ro"
        with sqlite3.connect(uri, uri=True) as conn:
            db_ok = conn.execute("PRAGMA integrity_check").fetchone() == ("ok",)
            db_runs = conn.execute("SELECT COUNT(*) FROM runs").fetchone()[0]
    except Exception:
        db_ok = False

    upstream_ok = False
    if EMBEDDED_WSGI:
        upstream_ok = app.state.embedded_flask is not None
    elif app.state.http is not None:
        try:
            upstream_resp = await app.state.http.get("/health")
            upstream_ok = upstream_resp.status_code == 200
        except Exception:
            upstream_ok = False

    healthy = db_ok and upstream_ok and db_runs == EXPECTED_RUNS
    return JSONResponse(
        status_code=200 if healthy else 503,
        content={
            "status": "healthy" if healthy else "degraded",
            "mode": "read-only",
            "experiment": "ticket-router",
            "runs_verified": db_runs,
            "db_integrity": db_ok,
            "upstream_mlflow": upstream_ok,
        },
    )


@app.api_route("/{full_path:path}", methods=["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
async def proxy_readonly(request: Request, full_path: str):
    method = request.method.upper()
    if method not in ALLOWED_METHODS:
        return forbidden_response(f"HTTP method '{method}' is disabled on this read-only MLflow dashboard.")

    norm_path = normalize_and_validate_path(request.url.path)
    if norm_path is None:
        return forbidden_response("Invalid request path.")

    if is_blocked_path(norm_path):
        return forbidden_response("Write, admin, secret, and artifact access routes are disabled.")

    body = b""
    if method == "POST":
        if norm_path not in ALLOWED_POST_PATHS:
            return forbidden_response(f"POST endpoint '{norm_path}' is not allowlisted for read-only viewing.")
        origin_hdr = request.headers.get("origin")
        host_hdr = request.headers.get("x-forwarded-host") or request.headers.get("host") or ""
        if origin_hdr:
            origin_netloc = urlparse(origin_hdr).netloc.lower()
            if host_hdr and origin_netloc != host_hdr.split(",")[0].strip().lower():
                return forbidden_response("Cross-origin POST requests are disabled on this read-only dashboard.")
        body = await request.body()
        if norm_path == "/graphql":
            text_body = body.decode("utf-8", errors="ignore")
            if GRAPHQL_MUTATION_RE.search(text_body):
                return forbidden_response("GraphQL mutations are disabled on this read-only MLflow dashboard.")
    elif not is_allowed_get(norm_path):
        return forbidden_response(f"Path '{norm_path}' is not allowlisted on this read-only MLflow dashboard.")

    if EMBEDDED_WSGI:
        if app.state.embedded_error:
            return JSONResponse(
                status_code=503,
                content={"error_code": "STARTUP_ERROR", "detail": app.state.embedded_error},
            )
        if app.state.embedded_flask is None:
            if norm_path == "/" and method in {"GET", "HEAD"}:
                return HTMLResponse(
                    status_code=200,
                    content=(
                        "<!doctype html><html><head><meta charset='utf-8'>"
                        "<meta http-equiv='refresh' content='3'>"
                        "<title>TicketRouter MLflow — Starting</title></head>"
                        "<body style='font-family:system-ui;padding:2rem;background:#0f172a;color:#e2e8f0'>"
                        "<h2>TicketRouter Read-Only MLflow Dashboard</h2>"
                        "<p>Warming up historical experiment tracking store (6 verified runs)... refreshing automatically.</p>"
                        "</body></html>"
                    ),
                    headers={"Cache-Control": "no-store", "X-TicketRouter-MLflow-Mode": "read-only"},
                )
            return JSONResponse(
                status_code=503,
                content={"error_code": "WARMING_UP", "detail": "MLflow dashboard is initializing; retry in a few seconds."},
                headers={"Retry-After": "3", "X-TicketRouter-MLflow-Mode": "read-only"},
            )

        import anyio

        if norm_path in {"/ajax-api/3.0/mlflow/server-info", "/api/3.0/mlflow/server-info"}:
            payload = await anyio.to_thread.run_sync(
                lambda: app.state.server_info_builder(tracking_mcp_enabled=False)
            )
            return JSONResponse(content=payload, headers={"X-TicketRouter-MLflow-Mode": "read-only"})

        return await anyio.to_thread.run_sync(
            _call_flask_wsgi,
            app.state.embedded_flask,
            method,
            norm_path,
            request.url.query.encode("latin-1"),
            dict(request.headers),
            body,
        )

    forward_headers = {
        k: v for k, v in request.headers.items()
        if k.lower() not in HOP_BY_HOP_HEADERS and k.lower() not in {"origin", "referer"}
    }
    forward_headers["host"] = UPSTREAM_URL.replace("http://", "").replace("https://", "")
    if method == "POST":
        forward_headers["origin"] = UPSTREAM_URL

    upstream_resp = await app.state.http.request(
        method=method,
        url=norm_path,
        params=request.query_params,
        headers=forward_headers,
        content=body if body else None,
    )

    resp_headers = {
        k: v for k, v in upstream_resp.headers.items()
        if k.lower() not in HOP_BY_HOP_HEADERS and k.lower() != "content-encoding"
    }
    resp_headers["X-TicketRouter-MLflow-Mode"] = "read-only"
    return Response(
        content=upstream_resp.content,
        status_code=upstream_resp.status_code,
        headers=resp_headers,
        media_type=upstream_resp.headers.get("content-type"),
    )
