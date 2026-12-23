# TicketRouter — Session Handover & Operational Checkpoint

**Updated**: `2026-12-23`  
**Branch**: `main` (backed up before final work at `backup/pre-final-completion` `1a16a55`)  
**Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Upstream Reference (`upstream`, `no_push`)**: `https://github.com/scott2srikanth1/ticketrouter` (`3611628bc1ecdb41c980941c1015015a6ef9b8a7`)

---

## Live Cloud Infrastructure Status

| Service | Live URL | Operational Notes |
| :--- | :--- | :--- |
| React Frontend | `https://ticketrouter-frontend-saj6.onrender.com` | Render Free Static Site auto-deployed from `main`; includes `#/model-performance` |
| FastAPI Backend | `https://ticketrouter-api-i13s.onrender.com` | Render Free Docker Web Service using `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` (ephemeral SQLite storage) |
| Read-Only MLflow UI | `https://sirish-ticketrouter-mlflow.onrender.com` | Render Free Docker Web Service (`ghcr.io/ysirishchandra-lgtm/ticketrouter-mlflow:v1.0.0`, embedded single-process WSGI, `6` historical runs, fail-closed `403` mutations) |
| Scheduled Monitoring | `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/workflows/monitor.yml` | Daily `08:00 AM IST` (`cron: "30 2 * * *"`) running Evidently `0.7.23` against Render API |

---

## Verification Summary at Handover

- **Backend Automated Suite**: `python -m pytest -v` -> **`14 passed`** (`tests/test_api.py` `6`, `tests/test_features_model.py` `5`, `tests/test_evaluation_and_mlflow_gateway.py` `3`).
- **Frontend Checks**: `npm run lint` (`0` errors) and `npm run build` (`dist/` compiled cleanly).
- **Executed Colab Confusion Matrix Notebook**: Recovered cleanly at `notebooks/Additional_Model_Evaluation/TicketRouter_Confusion_Matrix.ipynb` (`7061979`).
- **Local Presentation Directory**: Packaged offline (without binaries, datasets, credentials, or `.git`) at `C:\Users\User\Desktop\TicketRouter_Final_Presentation`.
