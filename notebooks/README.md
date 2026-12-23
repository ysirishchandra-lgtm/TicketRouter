# TicketRouter — Colab Notebooks Catalog

All Google Colab notebooks in this repository (preserved at root for backward compatibility and organized cleanly below):

| Folder | Notebook | Purpose | Saved Cell Outputs |
| :--- | :--- | :--- | :--- |
| `Part_01_Model_Training/` | [TicketRouter_Part1.ipynb](Part_01_Model_Training/TicketRouter_Part1.ipynb) | Steps 1–12: DVC setup, data prep, TF-IDF baseline, FastText training, MLflow | Draft template (`0/15`; execution verified via `metrics/`, Drive DVC & Drive MLflow DB) |
| `Part_01_Model_Training/` | [TicketRouter_Recovery.ipynb](Part_01_Model_Training/TicketRouter_Recovery.ipynb) | Original instructor recovery reference notebook (`upstream`) | Reference (`0/9`) |
| `Part_02_FastAPI_Serving/` | [TicketRouter_Part2.ipynb](Part_02_FastAPI_Serving/TicketRouter_Part2.ipynb) | Steps 13–16: FastAPI `/health`, Swagger `/docs`, 6-queue test, SQLite, `0.60` routing | Executed (`6/6` code cells) |
| `Part_03_React_Frontend/` | [TicketRouter_Part3.ipynb](Part_03_React_Frontend/TicketRouter_Part3.ipynb) | Steps 17–18: React frontend integration & proxy verification | Executed (`4/4` code cells) |
| `Part_04_Automated_Testing/` | [TicketRouter_Part4.ipynb](Part_04_Automated_Testing/TicketRouter_Part4.ipynb) | Steps 19–23: Unit (`5`), API integration (`6`), full `pytest -v` (`11 passed`) | Executed (`6/6` code cells) |
| `Part_05_GitHub_Actions_CICD/` | [TicketRouter_Part5.ipynb](Part_05_GitHub_Actions_CICD/TicketRouter_Part5.ipynb) | Steps 24–26: CI inspection & model release prep (`3189deb0...`) | Executed (`5/5` code cells) |
| `Part_06_Docker_and_Deployment/` | [TicketRouter_Part6.ipynb](Part_06_Docker_and_Deployment/TicketRouter_Part6.ipynb) | Steps 27–29: Docker Desktop, GHCR & Render verification | Partially cached (`1/4` saved; full verification in `docs/DEPLOYMENT_RESULTS.md` & `Part_08`) |
| `Part_07_Evidently_Monitoring/` | [TicketRouter_Part7.ipynb](Part_07_Evidently_Monitoring/TicketRouter_Part7.ipynb) | Steps 30–34: Evidently `0.7.23` monitoring against Render API | Executed (`7/7` code cells) |
| `Part_08_Final_Verification/` | [TicketRouter_Part8.ipynb](Part_08_Final_Verification/TicketRouter_Part8.ipynb) | Complete 12-item final verification audit across DVC, MLflow, Docker, Render, CI & Monitoring | Executed (`4/4` code cells) |
| `Additional_MLflow_Deployment/` | [TicketRouter_MLflow_Deployment.ipynb](Additional_MLflow_Deployment/TicketRouter_MLflow_Deployment.ipynb) | Read-only SQLite snapshot extraction & MLflow `3.19.0` route inspection (`6` runs preserved) | Executed (`3/3` code cells) |
| `Additional_Model_Evaluation/` | [TicketRouter_Confusion_Matrix.ipynb](Additional_Model_Evaluation/TicketRouter_Confusion_Matrix.ipynb) | Held-out `4,257`-ticket FastText 6x6 confusion matrix & confidence threshold analysis (`55.25%` acc, `53.31%` macro F1) | Pending live Colab `.ipynb` output capture (JSON/PNG outputs already exported to `experiment_results/model_evaluation/`) |
