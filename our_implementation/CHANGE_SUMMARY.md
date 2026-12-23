# Our Implementation — Engineering Changes Summary

**Student Author**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`)  
**Base Commit (`upstream`)**: `3611628bc1ecdb41c980941c1015015a6ef9b8a7`  
**Student Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`

All 72 files at commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7` belong to the original instructor starter repository (`scott2srikanth1/ticketrouter`). Below is the clear record of changes and additions authored during Parts 1–8 and final enhancements:

1. **Model Training Execution & DVC (`Part 1`)**: Prepared `17,026` train / `4,257` test splits (`Tobi-Bueck/customer-support-tickets`, `CC-BY-NC-4.0`) in Google Colab, ran TF-IDF baseline (`metrics/baseline.json`) and PyTorch EmbeddingBag FastText (`metrics/fasttext.json`), and archived artifacts to Drive DVC remote (`dvc.lock`).
2. **Colab Experiments (`Parts 1–8` & Extensions)**: Authored and tracked execution notebooks across Parts 1–8, read-only MLflow extraction, and held-out confusion matrix evaluation under [../notebooks/](../notebooks/README.md).
3. **Testing Corrections (`Part 4` & Final)**: Fixed `tests/test_api.py` `TestClient` lifespan startup `FileNotFoundError` by monkeypatching `app.main.TicketPredictor` before entering `TestClient`, and added `tests/test_evaluation_and_mlflow_gateway.py` (`14/14` tests green).
4. **CI/CD Corrections (`Part 5` & Final)**: Lowercased GHCR registry names in `.github/workflows/ci.yml` (`d71de02`), published model release `model-v1.0.0` (`ticketrouter-model-v1.zip`, SHA-256 `3189deb...`) with `CC-BY-NC-4.0` attribution, and granted GHCR Actions `Write` permission (`Run 51363747528` all 3 jobs green).
5. **Docker Publishing (`Part 6`)**: Built and verified `ticketrouter-api:v1.0.0` locally via Docker Desktop and published `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` & `:latest`.
6. **Render Deployment (`Parts 2, 3, 6`)**: Configured `frontend/vite.config.js` proxy and deployed Free Render FastAPI backend (`ticketrouter-api-i13s.onrender.com`) + React static site (`ticketrouter-frontend-saj6.onrender.com`) with CORS verification.
7. **Evidently Monitoring (`Part 7`)**: Fixed Evidently `0.7.23` `DataDefinition` column typing in `src/monitor.py` (`baa3cca`) and pointed `.github/workflows/monitor.yml` at the live Render API (scheduled `08:00 AM IST` cron, Run `51355672312` green).
8. **MLflow Cloud Dashboard (Additional Feature)**: Built standalone read-only container stack (`mlflow_deployment/`), resolved Render `512 MiB` OOM via single-process embedded Flask WSGI (`182–225 MiB` RAM), and deployed all 6 preserved runs at `https://sirish-ticketrouter-mlflow.onrender.com` with `12/12` `403` security enforcement.
9. **Confusion Matrix Evaluation (Additional Feature)**: Evaluated untouched FastText model across `4,257` held-out test records (`55.25%` accuracy, `53.31%` macro F1, `2,352` correct, `1,905` incorrect) in `TicketRouter_Confusion_Matrix.ipynb`.
10. **Model Performance Frontend (`frontend/src/pages/ModelPerformance.jsx`, `App.jsx`, `App.css`)**: Added interactive `6 x 6` heatmap (`Counts` / `Percentages (%)` toggle, hover/touch cell details), class-wise chart & table, baseline vs FastText comparison, error pair table, educational notes, and safe PNG/CSV/JSON downloads.
11. **Documentation & Evidence**: Compiled organized artifacts, reports, architectural diagrams, viva guides, and reproducible scripts under `documentation/`, `experiment_results/`, `reports/`, `screenshots/`, and root guides.

- **Modified starter files copied in**: [modified_files/](modified_files/)
- **New engineering files copied in**: [new_files/](new_files/)
- **Unified code patch (`3611628..HEAD`)**: [changes.patch](changes.patch)
