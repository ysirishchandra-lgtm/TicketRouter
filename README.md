# TicketRouter — FDE + MLOps Project Workspace

Student implementation repository for the **TicketRouter** support-ticket classification and MLOps workflow.

- **Student Repository (`origin`)**: https://github.com/ysirishchandra-lgtm/TicketRouter
- **Original Source & Attribution (`upstream`)**: https://github.com/scott2srikanth1/ticketrouter (base history preserved from commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7`)

---

## Current Project Status

| Lab Part | Description | Status | Tracker & Notebook |
| :--- | :--- | :--- | :--- |
| **Part 1** (Steps 1–12) | Data preparation, TF-IDF baseline, PyTorch FastText training, MLflow & DVC | Completed | [PART_1_PROGRESS.md](PART_1_PROGRESS.md) · [TicketRouter_Part1.ipynb](TicketRouter_Part1.ipynb) |
| **Part 2** (Steps 13–16) | FastAPI serving, Swagger `/docs`, 6-queue inference, SQLite, `0.60` routing | Completed | [PART_2_PROGRESS.md](PART_2_PROGRESS.md) · [TicketRouter_Part2.ipynb](TicketRouter_Part2.ipynb) |
| **Part 3** (Steps 17–18) | React + Vite frontend integration | Completed | [PART_3_PROGRESS.md](PART_3_PROGRESS.md) · [TicketRouter_Part3.ipynb](TicketRouter_Part3.ipynb) |
| **Part 4** (Steps 19–23) | Automated unit & API integration tests (`11 passed`) and HTTPX CI parity | Completed | [PART_4_PROGRESS.md](PART_4_PROGRESS.md) · [TicketRouter_Part4.ipynb](TicketRouter_Part4.ipynb) |
| **Part 5** (Steps 24–26) | GitHub Actions CI/CD inspection & validation (`Backend` + `Frontend` green; Docker release pending Part 6) | Completed | [PART_5_PROGRESS.md](PART_5_PROGRESS.md) · [TicketRouter_Part5.ipynb](TicketRouter_Part5.ipynb) |
| **Parts 6–8** | Model release, Docker/GHCR publishing, hosted deployment, Evidently monitoring | Pending Approval | — |

---

## Key Architecture & Documentation

- **ML Pipeline**: `src/prepare.py`, `src/baseline.py`, `src/features.py`, `src/model.py`, `src/train.py`, `src/tracking.py`, `dvc.yaml`, `params.yaml`
- **Serving API**: `app/main.py`, `app/predictor.py`, `app/database.py`
- **Frontend**: `frontend/src/App.jsx`, `frontend/src/services/api.js`, `frontend/src/pages/{SubmitTicket,ManagerDashboard,AllTickets}.jsx`
- **Automated Tests**: `tests/test_features_model.py` (5 unit tests), `tests/test_api.py` (6 API integration tests)
- **CI/CD & Container**: `.github/workflows/ci.yml`, `Dockerfile`
- **Guides & Evidence**:
  - [docs/ANTIGRAVITY_COLAB_WORKFLOW.md](docs/ANTIGRAVITY_COLAB_WORKFLOW.md)
  - [docs/PART_4_AUTOMATED_TESTING_GUIDE.md](docs/PART_4_AUTOMATED_TESTING_GUIDE.md) · [docs/AUTOMATED_TEST_RESULTS.md](docs/AUTOMATED_TEST_RESULTS.md)
  - [docs/PART_5_CICD_GUIDE.md](docs/PART_5_CICD_GUIDE.md) · [docs/GITHUB_ACTIONS_RESULTS.md](docs/GITHUB_ACTIONS_RESULTS.md) · [docs/CI_CD_ARCHITECTURE.md](docs/CI_CD_ARCHITECTURE.md) · [docs/MODEL_RELEASE_GUIDE.md](docs/MODEL_RELEASE_GUIDE.md)
  - [docs/STEP_BY_STEP_LOG.md](docs/STEP_BY_STEP_LOG.md) · [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) · [SESSION_HANDOVER.md](SESSION_HANDOVER.md)
