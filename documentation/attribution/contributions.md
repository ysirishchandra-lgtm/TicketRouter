# Student Contributions & Implementation Ledger

**Project**: TicketRouter — AI-Powered Customer Support Ticket Routing  
**Student**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`)  
**Student Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Original Instructor Repository (`upstream`)**: `https://github.com/scott2srikanth1/ticketrouter` (base commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7`)

All original instructor source code (`app/`, `src/`, `frontend/` baseline UI, `dvc.yaml`, `params.yaml`, core workflows) is preserved with full credit in [SOURCE_ATTRIBUTION.md](SOURCE_ATTRIBUTION.md) and [original_source/](../../original_source/). This document catalogs student-authored engineering fixes, notebooks, tests, CI/CD resolutions, cloud deployments, monitoring integration, and model evaluation enhancements built on top of `3611628`.

---

## 1. Chronological Engineering Contributions (`3611628` -> `feature/final-project-completion`)

| Commit | Part / Phase | Summary of Engineering Contribution | Key Files |
| :--- | :--- | :--- | :--- |
| `96c99d3` | Part 1 | Initialized hybrid Antigravity + Google Colab + Google Drive workflow, progress tracking, and session handover structure | `docs/ANTIGRAVITY_COLAB_WORKFLOW.md`, `PART_1_PROGRESS.md`, `SESSION_HANDOVER.md` |
| `08dada2` | Part 1 | Authored structured 12-step Part 1 Colab training, MLflow, and DVC execution notebook (`17,026` train / `4,257` test, TF-IDF Baseline & FastText EmbeddingBag) | `TicketRouter_Part1.ipynb` |
| `474ebba`, `7fe873b` | Part 2 | Authored & executed FastAPI inference verification notebook (`TKT-000001`–`TKT-000008`, all 6 queues, SQLite persistence, `0.60` routing check) | `TicketRouter_Part2.ipynb`, `PART_2_PROGRESS.md` |
| `192d1db`, `9962888` | Part 3 | Configured Vite same-origin `/api` proxy for seamless Colab/local E2E integration and verified React ticket workflow | `frontend/vite.config.js`, `TicketRouter_Part3.ipynb`, `PART_3_PROGRESS.md` |
| `353e09b`, `0a83fc1`, `4185119` | Part 4 | Fixed `TestClient` lifespan `FileNotFoundError` (`models/config.json`) in CI by patching `TicketPredictor` across `app.main` during fixture setup; verified `11/11` tests green | `tests/test_api.py`, `TicketRouter_Part4.ipynb`, `PART_4_PROGRESS.md` |
| `d71de02`, `9ab300c`, `3c7bfc1` | Part 5 | Fixed uppercase repository slug bug in GHCR container tagging (`ghcr.io/${{ ... }}` -> explicit lowercase `ghcr.io/ysirishchandra-lgtm/ticketrouter`) and documented CI `model-v1.0.0` blocker | `.github/workflows/ci.yml`, `TicketRouter_Part5.ipynb`, `PART_5_PROGRESS.md` |
| `9b10693`, `4582fba` | Part 6 | Built Docker image locally (`ticketrouter-api:v1.0.0`), published public GHCR image, deployed Render backend (`ticketrouter-api-i13s.onrender.com`) & frontend (`ticketrouter-frontend-saj6.onrender.com`) with CORS & hosted E2E evidence | `TicketRouter_Part6.ipynb`, `PART_6_PROGRESS.md`, `docs/DEPLOYMENT_RESULTS.md` |
| `0f4ca52`, `baa3cca`, `b92737d`, `9696ac1` | Part 7 | Diagnosed Evidently `0.7.23` type-inference failure on `5`-row `DataFrame`s and implemented explicit `DataDefinition` (`numerical_columns`, `categorical_columns`), restoring drift reporting & scheduled `08:00 AM IST` GitHub Actions monitoring (Run `51355672312`) | `src/monitor.py`, `TicketRouter_Part7.ipynb`, `PART_7_PROGRESS.md`, `docs/MONITORING_RESULTS.md` |
| `c66c2f3`, `edce644`, `1a16a55` | Part 8 | Executed full 12-item final verification audit notebook across Colab, DVC, MLflow, Docker, Render, and Actions; added `PART_8_PROGRESS.md` and live evidence | `TicketRouter_Part8.ipynb`, `PART_8_PROGRESS.md` |
| `9ca7863`, `91212b4` | Final Consolidated & Enhancements | Published `model-v1.0.0` release with `CC-BY-NC-4.0` attribution resolving CI Docker push (Run `51363747528` all 3 jobs green); built independent single-process read-only MLflow cloud deployment (`mlflow_deployment/`, Render `sirish-ticketrouter-mlflow`); computed 6x6 held-out confusion matrix & added interactive React **Model Performance** page (`ModelPerformance.jsx`) + `3` regression tests (`14/14` passing) | `mlflow_deployment/*`, `frontend/src/pages/ModelPerformance.jsx`, `frontend/src/App.jsx`, `experiment_results/*`, `reports/*`, `documentation/*`, `original_source/*`, `tests/test_evaluation_and_mlflow_gateway.py` |

---

## 2. Modified Existing Files (`upstream` -> `feature/final-project-completion`)

1. [tests/test_api.py](../../tests/test_api.py): Added `TICKETROUTER_MODEL_DIR` and `monkeypatch.setattr("app.main.TicketPredictor", ...)` inside the `client` fixture so FastAPI lifespan startup succeeds without committed `models/` binaries while preserving real `MockPredictor` tests.
2. [.github/workflows/ci.yml](../../.github/workflows/ci.yml): Lowercased GHCR registry reference (`ghcr.io/ysirishchandra-lgtm/ticketrouter`) for Docker OCI compliance.
3. [src/monitor.py](../../src/monitor.py): Added explicit Evidently `DataDefinition(numerical_columns=["text_length", "word_count"], categorical_columns=["queue"])` inside `run_monitoring()`.
4. [frontend/vite.config.js](../../frontend/vite.config.js): Configured development proxy (`/api`, `/health`) cleanly via `VITE_API_BASE_URL` / local port forwarding.
5. [frontend/src/App.jsx](../../frontend/src/App.jsx) & [frontend/src/App.css](../../frontend/src/App.css): Added **Model Performance** navigation tab (`#/model-performance`), routing, and interactive confusion-matrix / comparison grid styles without modifying ticket intake, dashboard, or listing behavior.
6. [.gitignore](../../.gitignore): Scoped raw monitoring patterns (`reports/monitoring_status_*.json`, `reports/drift_report_*.html`) so curated submission reports in `reports/` remain trackable while preventing generated report clutter.

---

## 3. Standalone Student Additions

- **Colab Execution Notebooks**: `TicketRouter_Part1.ipynb`–`TicketRouter_Part8.ipynb`, `TicketRouter_MLflow_Deployment.ipynb`, and `notebooks/Additional_Model_Evaluation/TicketRouter_Confusion_Matrix.ipynb`.
- **Independent Read-Only MLflow Service**: `mlflow_deployment/` (`Dockerfile`, `readonly_gateway.py`, `start.sh`, `requirements.txt`, `scripts/verify_database.py`, `seed/mlflow-deployment.db`).
- **Model Performance UI & Evaluation Suite**: `frontend/src/pages/ModelPerformance.jsx`, `frontend/src/data/*.json`, `frontend/public/evaluation/*.png`, `experiment_results/model_evaluation/*`, `tests/test_evaluation_and_mlflow_gateway.py`.
- **Submission & Engineering Documentation**: `original_source/`, `our_implementation/`, `experiment_results/`, `reports/`, `documentation/`, `screenshots/`, `docs/{SOURCE_CODE_MAP,CI_FAILURE_CASE_STUDY,MODEL_EVALUATION_GUIDE,CONFUSION_MATRIX_RESULTS,MLFLOW_CLOUD_DEPLOYMENT,MLFLOW_SECURITY_AND_LIMITATIONS,FINAL_PROJECT_REPORT}.md`, `REPRODUCIBILITY_GUIDE.md`, `SOURCE_ATTRIBUTION.md`, `PROJECT_INDEX.md`, `SUBMISSION_CHECKLIST.md`.
