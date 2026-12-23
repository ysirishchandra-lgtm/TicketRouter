# TicketRouter — Project Repository Index

Quick faculty navigation map for operational code, instructor attribution, student changes, Google Colab notebooks, experiment results, reports, screenshots, and live cloud links.

---

## 1. Live Deployed Services

- **Frontend Application**: `https://ticketrouter-frontend-saj6.onrender.com`
- **Model Performance Page**: `https://ticketrouter-frontend-saj6.onrender.com/#/model-performance`
- **FastAPI Backend Health**: `https://ticketrouter-api-i13s.onrender.com/health`
- **Swagger Interactive API**: `https://ticketrouter-api-i13s.onrender.com/docs`
- **Read-Only MLflow Dashboard**: `https://sirish-ticketrouter-mlflow.onrender.com`
- **GitHub Actions CI/CD & Monitoring**: `https://github.com/ysirishchandra-lgtm/TicketRouter/actions`

---

## 2. Core Application & Infrastructure (Operational Paths Preserved)

| Path | Responsibility |
| :--- | :--- |
| [app/](../../app/) | FastAPI serving API, SQLite ticket store (`ticketrouter.db` runtime), confidence threshold (`0.60`) router |
| [src/](../../src/) | Data preparation (`prepare.py`), TF-IDF baseline (`baseline.py`), FastText model (`features.py`, `model.py`, `train.py`, `tracking.py`), Evidently drift monitoring (`monitor.py`) |
| [frontend/](../../frontend/) | React 19 + Vite UI including customer intake, Manager Dashboard, All Tickets, and Model Performance |
| [tests/](../../tests/) | Automated pytest suite (`5` feature/model unit tests + `6` FastAPI integration tests + `3` evaluation & MLflow gateway tests = `14` total) |
| [mlflow_deployment/](../../mlflow_deployment/) | Standalone container service hosting `ticket-router` (`6` runs) behind fail-closed read-only FastAPI gateway (`MLFLOW_EMBEDDED_WSGI=1`) |
| [.github/workflows/](../../.github/workflows/) | Continuous integration (`ci.yml`) and scheduled `08:00 AM IST` drift monitoring (`monitor.yml`) |
| [dvc.yaml](../../dvc.yaml), [dvc.lock](../../dvc.lock), [params.yaml](../../params.yaml) | Reproducible DVC pipeline backed by Google Drive remote storage |
| [Dockerfile](../../Dockerfile), [reference_monitoring.csv](../../reference_monitoring.csv) | Production inference container build & 17,026-row privacy-conscious baseline distribution |

---

## 3. Faculty & Review Folders

| Folder | Contents | Index |
| :--- | :--- | :--- |
| `original_source/` | Pinned upstream reference (`3611628bc1ecdb41c980941c1015015a6ef9b8a7`), license compliance, retrieval CLI | [original_source/README.md](../../original_source/README.md) |
| `our_implementation/` | Unified `3611628..HEAD` diff (`changes.patch`), modified/new files, engineering changelog | [our_implementation/CHANGE_SUMMARY.md](../../our_implementation/CHANGE_SUMMARY.md) |
| `notebooks/` | Executed Google Colab notebooks for Parts 1–8, MLflow export, and Confusion Matrix evaluation | [notebooks/README.md](../../notebooks/README.md) |
| `experiment_results/` | Baseline metrics, FastText validation/test metrics, DVC YAML/lock, MLflow run summaries, 6x6 confusion matrix JSON & PNGs | [experiment_results/README.md](../../experiment_results/README.md) |
| `reports/` | Automated test logs, deployment reports, and Evidently drift monitoring HTML + JSON outputs | [reports/README.md](../../reports/README.md) |
| `screenshots/` | Categorized browser, Colab, GitHub Actions, Render, Evidently, and MLflow visual proof | [screenshots/README.md](../../screenshots/README.md) |
| `documentation/` | Architecture diagrams, part-by-part guides, troubleshooting logs, viva & presentation guides | [documentation/README.md](../README.md) |

---

## 4. Top-Level Submission & Governance Documents

- [FINAL_PROJECT_REPORT.md](FINAL_PROJECT_REPORT.md) — Complete engineering report across Parts 1–8 and cloud/evaluation extensions.
- [SUBMISSION_CHECKLIST.md](SUBMISSION_CHECKLIST.md) — Verified checklist covering original manual items and additional deliverables.
- [CONTRIBUTIONS.md](../attribution/contributions.md) — Chronological attribution of all student commits (`96c99d3` onward).
- [SOURCE_ATTRIBUTION.md](../attribution/source_attribution.md) — Dataset (`CC-BY-NC-4.0`) and upstream attribution statement.
- [REPRODUCIBILITY_GUIDE.md](../implementation/reproducibility_guide.md) — Step-by-step instructions to reproduce tests, containers, DVC recovery, and frontend locally.
- [SESSION_HANDOVER.md](../development_history/session_handover.md) — Latest operational state and checkpoint log.
