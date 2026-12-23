# Independent MLflow Cloud Deployment Results

**Live Dashboard URL**: `https://sirish-ticketrouter-mlflow.onrender.com`  
**Render Service**: `sirish-ticketrouter-mlflow` (`srv-dcm09gc0916s73aqbrog`, Free Tier `$0.00 / month`)  
**Published Container**: `ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0` (`sha256:93231a2249cefa8c82da439dc56e0276e8b609cd008a97fa14abc96a5f586596`, anonymous GHCR `HTTP 200`)  
**Seed DB SHA-256**: `849a9d3e3c3a9e260d0031600361bee994db0b64cb695d1556500fe05c2ca854`

---

## 1. Resource & Boot Performance (`450 MiB` Constrained Docker & Render Free Tier)

| Metric | Initial Multi-Process CLI | Single-Process Embedded WSGI Fix |
| :--- | :--- | :--- |
| Container Processes (PIDs) | `147` (Huey executor workers) | `9–10` |
| Resident RAM Usage | `1.191 GiB` (**OOM `>512Mi` on Render**) | `182.2–225.2 MiB` |
| Initial Port Bind (`0.0.0.0:$PORT`) | Blocked on internal port `5005` (`Port scan timeout`) | `T+2.9s` (`HTTP 200` on `/`) |
| Full Store Warm-Up (`/health` `200`) | Failed on Render Free Tier | `T+9.1s` (constrained Docker), `HTTP 200` live |

---

## 2. Verified Live Experiment Runs (`ticket-router`, Experiment ID `1`)

| Run ID | Run Name | Status | Key Recorded Metrics |
| :--- | :--- | :--- | :--- |
| `5d633ed9f5aa41cf964dc39866490364` | `ticketrouter-fasttext-unweighted-dim50-ng2` | `FINISHED` | `val_accuracy=0.543746330005872`, `val_macro_f1=0.5271659133906895`, `train_loss=0.45629467677089786`, `train_seconds=138.25483751296997` |
| `284fc18f63114da29c0e720844d46f8c` | `baseline-tfidf-logreg` | `FINISHED` | `accuracy=0.5586093493070238`, `macro_f1=0.49571954685422126`, `train_seconds=24.45515251159668` |
| `78b364eca5a3452091306c97af46f9ef` | `ticketrouter-fasttext-unweighted-dim50-ng2` | `FINISHED` | `val_accuracy=0.543746330005872`, `val_macro_f1=0.5271659133906895`, `train_loss=0.45629467677089786`, `train_seconds=139.07661199569702` |
| `24f9559aea0841bcb08c770274516fab` | `baseline-tfidf-logreg` | `FINISHED` | `accuracy=0.5586093493070238`, `macro_f1=0.49571954685422126`, `train_seconds=24.459094524383545` |
| `4fb600cec939489986b9e955cae59f0d` | `ticketrouter-fasttext-unweighted-dim50-ng2` | `FINISHED` | `val_accuracy=0.543746330005872`, `val_macro_f1=0.5271659133906895`, `train_loss=0.45629467677089786`, `train_seconds=173.52353262901306` |
| `8ad0cc115a154e72ac0d12c7ec09a649` | `baseline-tfidf-logreg` | `FINISHED` | `accuracy=0.5586093493070238`, `macro_f1=0.49571954685422126`, `train_seconds=27.880194902420044` |

---

## 3. Live Browser & API Evidence

- `GET https://sirish-ticketrouter-mlflow.onrender.com/health`: `HTTP 200` (`status="healthy"`, `mode="read-only"`, `experiment="ticket-router"`, `runs_verified=6`, `db_integrity=true`, `upstream_mlflow=true`).
- `GET /ajax-api/2.0/mlflow/metrics/get-history?run_id=5d633ed9f5aa41cf964dc39866490364&metric_key=val_macro_f1`: `HTTP 200`, `10` epoch points verified.
- `POST /graphql` read query: `HTTP 200` returning `experimentId="1"`, `name="ticket-router"`.
- UI edit tag mutation attempt (`POST /ajax-api/2.0/mlflow/experiments/set-experiment-tag`): blocked with **`HTTP 403 PERMISSION_DENIED`**.
- **Captured Live Evidence Screenshots**:
  - [mlflow_live_home.png](../../screenshots/mlflow/mlflow_live_home.png)
  - [mlflow_live_6runs.png](../../screenshots/mlflow/mlflow_live_6runs.png)
  - [mlflow_live_fasttext_charts.png](../../screenshots/mlflow/mlflow_live_fasttext_charts.png)
  - [mlflow_live_compare_top.png](../../screenshots/mlflow/mlflow_live_compare_top.png)
  - [mlflow_live_compare_metrics.png](../../screenshots/mlflow/mlflow_live_compare_metrics.png)
  - [mlflow_live_security_verify.png](../../screenshots/mlflow/mlflow_live_security_verify.png)
