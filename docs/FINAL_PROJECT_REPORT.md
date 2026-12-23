# TicketRouter — Final Project Engineering Report

**Student**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`)  
**Student Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Original Instructor Repository (`upstream`)**: `https://github.com/scott2srikanth1/ticketrouter` (pinned base commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7`, license: unstated/`null`)  
**Dataset Attribution**: [`Tobi-Bueck/customer-support-tickets`](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets) (`doi:10.57967/hf/6184`, **CC-BY-NC-4.0**)

---

## 1. Executive Summary

TicketRouter is an end-to-end MLOps and AI customer support classification system covering reproducible data pipelines, dual-model experimentation, FastAPI serving with confidence-based human-in-the-loop escalation, React analytics and offline evaluation visualization, automated regression testing, CI/CD Docker publishing, free-tier cloud deployment, read-only MLflow telemetry hosting, and scheduled data drift monitoring.

All **8 original lab manual parts (Steps 1–34)** and all **additional enhancement deliverables** (automated Docker CI release resolution, read-only cloud MLflow dashboard, offline held-out `4,257`-ticket confusion matrix analysis, and interactive React Model Performance UI) are implemented, verified, and live on free cloud infrastructure.

---

## 2. Deployed Cloud Architecture & Live Endpoints

| Component | Platform & Plan | Verified Public URL | Current Verified Status |
| :--- | :--- | :--- | :--- |
| React Frontend UI | Render Static Site (Free) | `https://ticketrouter-frontend-saj6.onrender.com` | **Live** (`HTTP 200`, Model Performance included) |
| Model Performance UI | Render Static Site (Free) | `https://ticketrouter-frontend-saj6.onrender.com/#/model-performance` | **Live** (6x6 interactive matrix, charts, CSV/JSON/PNG) |
| FastAPI Inference API | Render Web Service (Free Docker) | `https://ticketrouter-api-i13s.onrender.com` | **Healthy** (`HTTP 200`, `model_loaded: true`) |
| Swagger OpenAPI Docs | Render Web Service (Free Docker) | `https://ticketrouter-api-i13s.onrender.com/docs` | **Live** (`HTTP 200`, interactive schema) |
| Read-Only MLflow UI | Render Web Service (Free Docker) | `https://sirish-ticketrouter-mlflow.onrender.com` | **Healthy** (`HTTP 200`, `6` runs, `12/12` `403` guards) |
| Inference Image Registry | GitHub Container Registry (Public) | `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` | **Public** (`sha256:18d666...`, CI updates `:latest`) |
| MLflow Image Registry | GitHub Container Registry (Public) | `ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0` | **Public** (`sha256:93231a...`) |
| Model Release Archive | GitHub Releases | `https://github.com/ysirishchandra-lgtm/TicketRouter/releases/tag/model-v1.0.0` | **Published** (`ticketrouter-model-v1.zip`, SHA-256 `3189deb...`) |

---

## 3. Dataset Preparation & DVC Pipeline (`Part 1`)

- **Prepared Split**: `21,283` cleaned English customer support tickets split cleanly via 80/20 stratified split into **`17,026` training rows** and **`4,257` held-out test rows** across `6` target queues (`data/prepared/train.csv`, `data/prepared/test.csv`).
- **DVC Remote Storage**: Versioned cleanly in Google Drive (`/content/drive/MyDrive/ticketrouter-dvc`, manifests `9a/c91afaa48633cbe793ba4bc24f61ed.dir` and `8c/ef1d232fe38ac7feb5b04fe1165712.dir`, locked in `dvc.lock`).
- **Saved Trained Model Artifacts (`models/`)**:
  - `config.json`: `407` bytes (`sha256:92adac75724d8082aaa925ff07313a65290c3d12616a2873580845462ac4c5aa`)
  - `featurizer.json`: `77,133` bytes (`sha256:1fad21d5e1f7f774932167918dd5bf479af7e7c77c5b0c43318646b85dd98ebd`)
  - `model.pt`: `40,890,895` bytes (`sha256:b69a6a72f089734f3d317985c1dfba04b2d9f84c2a844c367880be2d9b546e05`)
  - `weights.npz`: `40,889,592` bytes (`sha256:1429afe4d56c9196ef1e7ff8aec79134b40017166a1d109456ad74fe72273615`)

---

## 4. Model Training & Held-Out Confusion Matrix Evaluation (`Parts 1 & Evaluation Extension`)

All training completed in Google Colab (`TicketRouter_Part1.ipynb` -> MLflow run `5d633ed9f5aa41cf964dc39866490364`, best epoch `10`). Held-out test evaluation was verified in read-only Colab notebook [TicketRouter_Confusion_Matrix.ipynb](notebooks/Additional_Model_Evaluation/TicketRouter_Confusion_Matrix.ipynb) without retraining or weight modification:

| Metric | TF-IDF + Logistic Regression | PyTorch FastText (`EmbeddingBag`) |
| :--- | :---: | :---: |
| Held-Out Test Accuracy | **55.86%** (`0.558609`) | 55.25% (`0.552502`) |
| Held-Out Macro F1-Score | 49.57% (`0.495720`) | **53.31%** (`0.533122`) |
| Held-Out Macro Precision / Recall | — | `56.10%` / `51.76%` |
| Weighted F1-Score | — | `54.74%` (`0.547374`) |
| Training Duration | `24.46s` | `138.25s` (10 epochs) |
| Confusion Matrix Available | No (unserialized model) | **Yes (`4,257` test records)** |

### Verified 6 x 6 FastText Confusion Matrix (`N = 4,257`, `2,352` Correct / `1,905` Incorrect)

| Actual \ Predicted | Billing | Cust. Svc | IT Support | Product | Returns | Technical | Row Support |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Billing and Payments** | **382** | 36 | 8 | 14 | 5 | 39 | 484 |
| **Customer Service** | 24 | **342** | 34 | 125 | 16 | 173 | 714 |
| **IT Support** | 8 | 46 | **235** | 56 | 7 | 215 | 567 |
| **Product Support** | 12 | 123 | 51 | **399** | 18 | 283 | 886 |
| **Returns and Exchanges** | 15 | 39 | 16 | 49 | **70** | 45 | 234 |
| **Technical Support** | 20 | 115 | 102 | 184 | 27 | **924** | 1,372 |

- **Class-Wise F1 Scores**: Billing and Payments (`80.85%`), Technical Support (`60.57%`), Customer Service (`48.34%`), Product Support (`46.58%`), IT Support (`46.40%`), Returns and Exchanges (`37.14%`).
- **0.60 Manual Review Threshold Impact**: On the held-out test split, predictions with confidence `>= 0.60` (`2,348 / 4,257`, `55.16%`) achieve **`68.57%` accuracy**, while lower-confidence predictions (`1,909`, `44.84%`, raw accuracy `38.87%`) escalate to `Manual Review`. Serving median CPU latency on the test suite was **`0.455–0.457 ms`** (`p95: 3.048–3.404 ms`).

---

## 5. Independent Read-Only MLflow Cloud Dashboard

To preserve academic transparency without altering the application container, all `6` historical `FINISHED` runs in experiment `ticket-router` (`mlflow.db` from Google Drive) were backed up via SQLite Backup API, stripped of local Colab paths (`mlflow_deployment/seed/mlflow-deployment.db`, SHA-256 `849a9d3e3c3a9e260d0031600361bee994db0b64cb695d1556500fe05c2ca854`), and deployed on Render (`https://sirish-ticketrouter-mlflow.onrender.com`):

- **512 MiB Render OOM Engineering Fix**: Replaced multi-process `mlflow server` CLI (`147` PIDs, `1.191 GiB`) with a single-process FastAPI fail-closed gateway embedding MLflow `3.19.0` Flask WSGI (`MLFLOW_EMBEDDED_WSGI=1`, background warm-up thread -> `~182–225 MiB` RAM, port bind in `2.9s`).
- **Fail-Closed Verification**: `12/12` automated API write/artifact/cross-origin probes plus live browser tag-edit tests returned **`HTTP 403 PERMISSION_DENIED`**.

---

## 6. Automated Testing, CI/CD & Drift Monitoring

- **Automated Test Suite (`14/14` Passing)**:
  - `tests/test_features_model.py` (`5/5`): tokenization, hashing, bigrams, unknown words, model output tensor shape.
  - `tests/test_api.py` (`6/6`): isolated `TestClient` lifespan startup (`353e09b`), `/health`, creation, lookup, listing, invalid priority, 404.
  - `tests/test_evaluation_and_mlflow_gateway.py` (`3/3`): matrix mathematical invariants, baseline/FastText comparison JSON, fail-closed `403` MLflow gateway suite.
- **Frontend Verification**: `oxlint` (`0` errors) and `vite build` (`2.22–3.40s`), verified live across `Create Ticket`, `Manager Overview`, `All Tickets`, and `Model Performance` (`TKT-000001` synthetic E2E creation and persistence verified on Render).
- **GitHub Actions CI/CD**: Run `51403507283` (`99daf58`) succeeded across **Backend validation** (`39s`), **Frontend validation** (`11s`), and **Build and publish Docker image** (`1m 31s`).
- **Evidently `0.7.23` Monitoring**: Explicit `DataDefinition` typing (`baa3cca`) runs on scheduled daily cron (`30 2 * * *`, `08:00 AM IST`, Actions Run `51355672312` green), evaluating privacy-conscious `text_length`, `word_count`, and `queue` features against `reference_monitoring.csv` (`17,026` rows).
