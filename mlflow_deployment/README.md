# TicketRouter — Independent Read-Only MLflow Dashboard (`mlflow_deployment/`)

Completely standalone container service for hosting the verified **TicketRouter** MLflow `3.19.0` experiment tracking history (`experiment="ticket-router"`, 6 preserved runs) in read-only mode on Docker Desktop and Render Free tier.

- **Independent from Application**: Does not alter the root `Dockerfile`, `app/`, `src/`, `frontend/`, or `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`.
- **Canonical Database**: Preserved untouched in Google Drive (`/content/drive/MyDrive/ticketrouter-mlflow/mlflow.db`).
- **Immutable Seed Snapshot**: `seed/mlflow-deployment.db` (SHA-256 `849a9d3e3c3a9e260d0031600361bee994db0b64cb695d1556500fe05c2ca854`), sanitized of local Colab filesystem paths while keeping all 6 runs, hyperparameters, metrics, epoch histories, and timestamps intact.

## Security Architecture (Fail-Closed)

1. `scripts/verify_database.py` validates seed SHA-256 + `PRAGMA integrity_check` + all 6 `FINISHED` run IDs, then copies to ephemeral runtime `/tmp/mlflow-runtime.db`.
2. In single-process embedded WSGI mode (`MLFLOW_EMBEDDED_WSGI=1`, `MLFLOW_SERVER_ENABLE_JOB_EXECUTION=false`), `readonly_gateway.py` binds `0.0.0.0:${PORT:-5001}` immediately in Uvicorn and warms `mlflow.server.app` in-process (~`182–225 MiB` RAM, zero Huey subprocesses, fitting comfortably within Render Free Tier's `512 MiB` memory limit).
3. `readonly_gateway.py` allows only UI static assets, verified read-only `GET` routes, and explicitly allowlisted read-only search `POST` / `GraphQL` query routes (rejecting `PUT`, `PATCH`, `DELETE`, GraphQL mutations, write endpoints, and artifact download routes with `403 Forbidden`).

## Local Docker Desktop Verification

```bash
docker build -t ticketrouter-mlflow:v1.0.0 ./mlflow_deployment
docker run -d --name ticketrouter-mlflow -p 127.0.0.1:5001:5001 ticketrouter-mlflow:v1.0.0
```

- Health: `http://localhost:5001/health`
- UI: `http://localhost:5001`
