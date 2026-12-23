# Independent MLflow Dashboard — Security Model & Limitations

**Live Endpoint**: `https://sirish-ticketrouter-mlflow.onrender.com`  
**Security Posture**: Fail-closed read-only FastAPI gateway (`mlflow_deployment/readonly_gateway.py`)

---

## 1. Fail-Closed Gateway Controls

Every inbound request passes through `readonly_gateway.py` before reaching the embedded MLflow `3.19.0` Flask WSGI application:

1. **HTTP Method Whitelist**: Only `GET`, `HEAD`, and allowlisted read-only `POST` endpoints (`experiments/search`, `runs/search`, `metrics/get-history-bulk`, `/graphql` query calls) are permitted. `PUT`, `PATCH`, `DELETE`, and `OPTIONS` immediately return **`HTTP 403`**.
2. **Explicit Path Allowlist & Traversal Rejection**:
   - Rejects null bytes, backslashes, `..` traversal segments, `/artifacts`, `get-artifact`, `upload-artifact`, `presigned`, `/gateway/`, `/webhooks`, `/secrets`, `/create`, `/delete`, `/update`, `/restore`, `/log-`, `/set-tag`, `/rename`, `/transition-stage`, `/prompt-optimization`, `/scorers`, and `/review-queues`.
3. **GraphQL Mutation Blocking**: Rejects `/graphql` `POST` payloads matching `\bmutation\b` with **`HTTP 403`**.
4. **Cross-Origin POST Protection**: Rejects `POST` requests whose `Origin` header host does not match the request `Host` / `X-Forwarded-Host` header with **`HTTP 403`**.
5. **Ephemeral Isolation**: Even if runtime state in `/tmp/mlflow-runtime.db` were ever restarted cleanly on Render, the container boot script re-copies the checksum-verified immutable seed (`mlflow_deployment/seed/mlflow-deployment.db`).

---

## 2. Live Verification Results (`sirish-ticketrouter-mlflow.onrender.com`)

Verified against `https://sirish-ticketrouter-mlflow.onrender.com`:

| Probe | Request | Observed HTTP | Outcome |
| :--- | :--- | :--- | :--- |
| Health check | `GET /health` | `200` | `status="healthy"`, `runs_verified=6`, `db_integrity=true` |
| Experiments read | `POST /ajax-api/2.0/mlflow/experiments/search` | `200` | Returned experiment `1` (`ticket-router`) |
| Runs read | `POST /ajax-api/2.0/mlflow/runs/search` | `200` | Returned all `6` `FINISHED` historical runs |
| Metric history read | `GET /ajax-api/2.0/mlflow/metrics/get-history` | `200` | Returned `10` epoch steps for `5d633ed9...` (`val_macro_f1`) |
| GraphQL read query | `POST /graphql` (`mlflowGetExperiment`) | `200` | Returned experiment `1` (`ticket-router`) |
| Create experiment | `POST /ajax-api/2.0/mlflow/experiments/create` | `403` | Blocked (`PERMISSION_DENIED`) |
| Create run | `POST /ajax-api/2.0/mlflow/runs/create` | `403` | Blocked (`PERMISSION_DENIED`) |
| Delete run | `POST /ajax-api/2.0/mlflow/runs/delete` | `403` | Blocked (`PERMISSION_DENIED`) |
| Log metric | `POST /ajax-api/2.0/mlflow/runs/log-metric` | `403` | Blocked (`PERMISSION_DENIED`) |
| Set tag | `POST /ajax-api/2.0/mlflow/runs/set-tag` | `403` | Blocked (`PERMISSION_DENIED`) |
| Register model | `POST /api/2.0/mlflow/registered-models/create` | `403` | Blocked (`PERMISSION_DENIED`) |
| GraphQL mutation | `POST /graphql` (`mutation { deleteRun }`) | `403` | Blocked (`PERMISSION_DENIED`) |
| Artifact path traversal | `GET /get-artifact?path=../../etc/passwd` | `403` | Blocked (`PERMISSION_DENIED`) |
| Artifact list | `GET /ajax-api/2.0/mlflow/artifacts/list?run_id=1` | `403` | Blocked (`PERMISSION_DENIED`) |
| Registered model delete | `DELETE /api/2.0/mlflow/registered-models/delete` | `403` | Blocked (`PERMISSION_DENIED`) |
| Run patch | `PATCH /ajax-api/2.0/mlflow/runs/update` | `403` | Blocked (`PERMISSION_DENIED`) |
| Cross-origin search | `POST /ajax-api/2.0/mlflow/runs/search` (`Origin: https://evil.example`) | `403` | Blocked (`Cross-origin POST requests are disabled`) |

Automated regression coverage is also included in [tests/test_evaluation_and_mlflow_gateway.py](../../tests/test_evaluation_and_mlflow_gateway.py).

---

## 3. Documented Limitations

1. **Read-Only Telemetry Snapshot**: No new training runs, metric writes, or tag mutations can be submitted to this public endpoint (`403 Forbidden` by design).
2. **Artifacts Intentionally Excluded**: Model binaries (`model.pt`, `40.89 MB`) and Drive artifact files are **not** bundled or downloadable from the public MLflow UI (`MLFLOW_SERVE_ARTIFACTS=false`). Model artifacts remain versioned in Drive DVC (`8c/ef1d...`) and published via GitHub Release `model-v1.0.0`.
3. **Render Free Tier Cold Start**: After `~15 minutes` of inactivity, Render Free Tier spins down the container. On wake, `/` serves an auto-refreshing warm-up page within seconds while background MLflow store initialization completes (`~10s` warm-up on fast burst CPU).
4. **MLflow 3.19.0 Default UI Toggle**: Opening experiment `ticket-router` initially displays the MLflow 3.x `GenAI` view (`0` traces). Switching to **`Model training` -> `Runs`** reveals all `6` scikit-learn and PyTorch training runs.
