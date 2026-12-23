# Independent MLflow Deployment Guide (Docker Desktop, GHCR & Render Free Tier)

## 1. Local Docker Build & Run (Port 5001)

```powershell
docker build -t ticketrouter-mlflow:v1.0.0 ./mlflow_deployment
docker run -d --name ticketrouter-mlflow -p 127.0.0.1:5001:5001 ticketrouter-mlflow:v1.0.0
```

## 2. Publish Separate Container Image to GHCR

```powershell
docker tag ticketrouter-mlflow:v1.0.0 ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0
docker push ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0
```

> Make `ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow` **Public** on GitHub Packages only after verifying `seed/mlflow-deployment.db` contains zero credentials, emails, private paths, or customer data (verified cleanly in `TicketRouter_MLflow_Deployment.ipynb`).

## 3. Deploy Free Render Web Service (`sirish-ticketrouter-mlflow`)

- **Option A (`Existing Image`)**:
  - Image: `ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0`
  - Instance Type: **`Free` (`$0 / month`)**
  - Health Check Path: `/health`
- **Option B (`Git-Backed Docker`)**:
  - Repository: `ysirishchandra-lgtm/TicketRouter` (`main`)
  - Root Directory: `mlflow_deployment`
  - Dockerfile Path: `Dockerfile`
  - Instance Type: **`Free` (`$0 / month`)**
  - Health Check Path: `/health`

## 4. Ephemeral Filesystem Behavior

On Render Free tier restarts/spin-downs, `/tmp/mlflow-runtime.db` is re-created cleanly at container boot from the immutable verified `seed/mlflow-deployment.db`. All 6 experiment runs survive container restarts automatically without paid persistent disks.
