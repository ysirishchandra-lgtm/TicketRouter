# Independent MLflow Cloud Deployment Architecture

**Live Public URL**: `https://sirish-ticketrouter-mlflow.onrender.com`  
**Render Service**: `sirish-ticketrouter-mlflow` (`srv-dcm09gc0916s73aqbrog`, Free Tier `$0.00 / month`)  
**Container Image**: `ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0` (`sha256:93231a2249cefa8c82da439dc56e0276e8b609cd008a97fa14abc96a5f586596`, Public)  
**MLflow Version**: `3.19.0`  
**Experiment Preserved**: `ticket-router` (`experiment_id="1"`, `6` `FINISHED` historical runs)

---

## 1. Design Separation

This deployment is **100% isolated** from the core TicketRouter serving stack:
- Does **not** modify root `Dockerfile`, `app/`, `src/`, `frontend/`, `TicketRouter` inference API (`https://ticketrouter-api-i13s.onrender.com`), or `.github/workflows/monitor.yml`.
- Lives in its own directory ([mlflow_deployment/](../../mlflow_deployment/)) and container repository (`ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow`).
- Uses an immutable, sanitized seed snapshot (`mlflow_deployment/seed/mlflow-deployment.db`) extracted read-only via SQLite Backup API from Google Drive (`/content/drive/MyDrive/ticketrouter-mlflow/mlflow.db`) in [TicketRouter_MLflow_Deployment.ipynb](../../notebooks/09_MLflow_Deployment/TicketRouter_MLflow_Deployment.ipynb).

---

## 2. Database Sanitization & Boot Integrity

1. **Canonical Drive DB Preserved**: `/content/drive/MyDrive/ticketrouter-mlflow/mlflow.db` was never overwritten or mutated (`ticket-router`, `6` `FINISHED` runs intact).
2. **Sanitized Seed (`mlflow-deployment.db`, `1,073,152` bytes, SHA-256 `849a9d3e3c3a9e260d0031600361bee994db0b64cb695d1556500fe05c2ca854`)**:
   - Local Colab filesystem paths (`file:///content/...`) and generic `root` user tag metadata were sanitized without altering run IDs, timestamps, statuses, hyperparameters, metric histories, or step counts.
3. **Runtime Startup Verification (`mlflow_deployment/scripts/verify_database.py`)**:
   - Validates seed SHA-256 (`849a9d3e...`), executes `PRAGMA integrity_check`, confirms all 6 exact run UUIDs are present in `FINISHED` status, and stages `/tmp/mlflow-runtime.db`.
   - Because Render Free Tier uses an ephemeral filesystem, `/tmp/mlflow-runtime.db` is deterministically re-staged from the immutable seed archive on every restart.

---

## 3. Single-Process Embedded WSGI Architecture (Render 512 MiB Fix)

Running the standalone `mlflow server` CLI spawned Huey task-executor worker subprocesses (`147` PIDs, `1.191 GiB` RAM) while blocking port `$PORT` binding until startup completed — hitting Render Free Tier's `Out of memory (used over 512Mi)` and port-scan timeout (`No open ports detected`).

To stay comfortably inside Render Free Tier limits (`512 MiB` RAM):
- `mlflow_deployment/start.sh` stages `/tmp/mlflow-runtime.db`, configures `_MLFLOW_SERVER_FILE_STORE`, `_MLFLOW_SERVER_REGISTRY_STORE`, `_MLFLOW_SERVER_ARTIFACT_ROOT`, and `MLFLOW_SERVER_ENABLE_JOB_EXECUTION=false`, and launches single-worker Uvicorn (`uvicorn readonly_gateway:app --host 0.0.0.0 --port ${PORT} --workers 1`).
- `mlflow_deployment/readonly_gateway.py` binds `0.0.0.0:${PORT}` immediately (`T+2.9s` in constrained `450 MiB` Docker testing) and warms `mlflow.server.app` + tracking/registry stores in a background daemon thread (`T+9.1s` until `/health` returns `200`).
- Container steady-state memory dropped from **`1.191 GiB`** (`147` PIDs) to **`182.2–225.2 MiB`** (`9–10` PIDs).

---

## 4. Reproducing Locally

```powershell
docker build -t ticketrouter-mlflow:v1.0.0 ./mlflow_deployment
docker run -d --name ticketrouter-mlflow --memory=450m -p 127.0.0.1:5001:5001 ticketrouter-mlflow:v1.0.0
```

- Health: `http://127.0.0.1:5001/health`
- UI: `http://127.0.0.1:5001` (Switch experiment view toggle from `GenAI` to **`Model training`** -> **`Runs`** to inspect all 6 ML runs.)
