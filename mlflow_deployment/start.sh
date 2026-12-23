#!/bin/sh
set -eu

SEED_DB="${MLFLOW_SEED_DB:-/app/seed/mlflow-deployment.db}"
RUNTIME_DB="${MLFLOW_RUNTIME_DB:-/tmp/mlflow-runtime.db}"
PUBLIC_PORT="${PORT:-5001}"

echo "[1/2] Verifying immutable seed database and staging runtime copy..."
python /app/scripts/verify_database.py --seed "$SEED_DB" --runtime "$RUNTIME_DB"

export MLFLOW_EMBEDDED_WSGI="1"
export MLFLOW_RUNTIME_DB="$RUNTIME_DB"
export _MLFLOW_SERVER_FILE_STORE="sqlite:///${RUNTIME_DB}"
export _MLFLOW_SERVER_REGISTRY_STORE="sqlite:///${RUNTIME_DB}"
export _MLFLOW_SERVER_ARTIFACT_ROOT="mlflow-artifacts:/"
export _MLFLOW_SERVER_SERVE_ARTIFACTS="false"
export MLFLOW_BACKEND_STORE_URI="sqlite:///${RUNTIME_DB}"
export MLFLOW_REGISTRY_STORE_URI="sqlite:///${RUNTIME_DB}"
export MLFLOW_DEFAULT_ARTIFACT_ROOT="mlflow-artifacts:/"
export MLFLOW_SERVE_ARTIFACTS="false"
export MLFLOW_SERVER_ENABLE_JOB_EXECUTION="false"
export MLFLOW_SERVER_ALLOWED_HOSTS="127.0.0.1:5001,127.0.0.1,localhost:5001,localhost"
export MLFLOW_DISABLE_TELEMETRY="true"

echo "[2/2] Starting single-process read-only MLflow gateway on 0.0.0.0:${PUBLIC_PORT}..."
exec uvicorn readonly_gateway:app --host 0.0.0.0 --port "${PUBLIC_PORT}" --workers 1
