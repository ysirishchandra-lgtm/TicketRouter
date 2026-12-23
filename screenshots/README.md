# TicketRouter — Organized Screenshots & Visual Evidence

All verification screenshots captured across browser sessions, Google Colab executions, Docker Desktop / GHCR, GitHub Actions, Render, Evidently reports, and the live read-only MLflow dashboard.

- **Canonical source copies**: `docs/evidence/` and `experiment_results/model_evaluation/`
- **Organized gallery structure**:
  - `Part_01_Model_Training/` – `Part_03_React_Frontend/`: No standalone `.png` screenshots were captured during Parts 1–3; all verified textual, API, SQLite, and Vite/proxy outputs are preserved inside the executed notebooks ([TicketRouter_Part2.ipynb](../notebooks/Part_02_FastAPI_Serving/TicketRouter_Part2.ipynb), [TicketRouter_Part3.ipynb](../notebooks/Part_03_React_Frontend/TicketRouter_Part3.ipynb)) and [STEP_BY_STEP_LOG.md](../docs/STEP_BY_STEP_LOG.md).
  - `Part_04_Automated_Testing/`: Colab `11 passed` pytest verification (`part4_colab_tests.png`)
  - `Part_05_GitHub_Actions_CICD/`: Releases blocker screenshot (`part5_github_releases_pending.png`) & GHCR Actions write access (`ghcr_ticketrouter_actions_write.png`)
  - `Part_06_Docker_and_Deployment/`: Local Docker `/docs`, Render backend `/health` & `/docs`, Render frontend E2E (`part6_*.png`, `part8_ghcr_package.png`)
  - `Part_07_Evidently_Monitoring/`: Colab monitoring output, GitHub Actions workflow runs (`51355672312`), Evidently HTML summary & drift charts (`part7_*.png`)
  - `Part_08_Final_Verification/`: Colab unit & integration tests, hosted Render E2E dashboard/tickets/Swagger, GitHub Actions Run `51363747528` Docker publishing (`part8_*.png`)
  - `MLflow_Cloud_Dashboard/`: Public GHCR package (`ghcr_mlflow_public.png`), local Docker (`mlflow_local_*.png`), and **live Render `sirish-ticketrouter-mlflow.onrender.com`** (`mlflow_live_home.png`, `mlflow_live_6runs.png`, `mlflow_live_fasttext_charts.png`, `mlflow_live_compare_top.png`, `mlflow_live_compare_metrics.png`, `mlflow_live_security_verify.png`)
  - `Model_Evaluation/`: Confusion matrix & normalized recall PNG heatmaps (`fasttext_confusion_matrix.png`, `fasttext_normalized_matrix.png`)
