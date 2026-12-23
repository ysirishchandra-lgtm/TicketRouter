# TicketRouter — Reproducibility Guide

Follow these exact steps to reproduce or inspect every layer of the TicketRouter FDE + MLOps project using free resources.

---

## 1. Repository Setup

```bash
git clone https://github.com/ysirishchandra-lgtm/TicketRouter.git
cd TicketRouter
git remote add upstream https://github.com/scott2srikanth1/ticketrouter.git
git remote set-url --push upstream no_push
```

---

## 2. Reproduce Part 1 ML Pipeline (Google Colab CPU + Drive Persistence)

Open [TicketRouter_Part1.ipynb](../../notebooks/01_Model_Training/TicketRouter_Part1.ipynb) in Google Colab and run sequentially:
1. Mount Google Drive (`ticketrouter-dvc` and `ticketrouter-mlflow`).
2. `pip install -r requirements.txt` (restart runtime if pre-loaded libraries upgrade).
3. Configure `MLFLOW_TRACKING_URI=sqlite:////content/drive/MyDrive/ticketrouter-mlflow/mlflow.db`.
4. Execute `dvc repro` (`python -m src.prepare` -> `src.baseline` & `src.train`), then `dvc push`.

> **Recover Existing Part 1 Without Retraining**: Open [TicketRouter_Recovery.ipynb](../../notebooks/01_Model_Training/TicketRouter_Recovery.ipynb) or [TicketRouter_Part8.ipynb](../../notebooks/08_Final_Verification/TicketRouter_Part8.ipynb), mount Google Drive, run `dvc pull data/prepared`, or download `ticketrouter-model-v1.zip` from [GitHub Release `model-v1.0.0`](https://github.com/ysirishchandra-lgtm/TicketRouter/releases/tag/model-v1.0.0) (SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`) and extract into `models/`.

---

## 3. Run Automated Tests & Bytecode Checks

```bash
pip install -r requirements-serve.txt "pytest>=8.0" "httpx>=0.27"
pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m compileall -q app src
python -m pytest tests/test_features_model.py -v   # 5 unit tests
python -m pytest tests/test_api.py -v              # 6 isolated API integration tests
python -m pytest tests/test_evaluation_and_mlflow_gateway.py -v
```

---

## 4. Run Local Application Container (`ticketrouter-api:v1.0.0`)

```bash
# Place config.json, model.pt, and featurizer.json into models/
docker build -t ticketrouter-api:v1.0.0 .
docker run -d --name ticketrouter-api -p 127.0.0.1:8000:8000 ticketrouter-api:v1.0.0
```
Open `http://localhost:8000/health` and `http://localhost:8000/docs`.

---

## 5. Run Local React Frontend (`frontend/`)

```bash
cd frontend
npm ci
# Create frontend/.env.local with VITE_API_BASE_URL=http://127.0.0.1:8000
npm run lint
npm run build
npm run dev -- --host 0.0.0.0 --port 5173
```

---

## 6. Run Independent Read-Only MLflow Dashboard (`mlflow_deployment/`)

```bash
docker build -t ticketrouter-mlflow:v1.0.0 ./mlflow_deployment
docker run -d --name ticketrouter-mlflow -p 127.0.0.1:5001:5001 ticketrouter-mlflow:v1.0.0
```
Open `http://localhost:5001` (toggle `Model training` in the left panel to view the 6 runs in `ticket-router`).

---

## 7. Run Evidently Data Drift Monitoring

```bash
pip install -r requirements-monitor.txt
# Ensure TICKETROUTER_API_URL points to a reachable /api/tickets endpoint with >= 1 ticket
python -m src.monitor
```
Generated outputs appear under `reports/` (`monitoring_status_<UTC>.json` and `drift_report_<UTC>.html`).
