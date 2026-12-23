# TicketRouter

TicketRouter is an AI-based customer support system. It reads a customer complaint and sends it to the correct support team. When prediction confidence is below 0.60, it routes the ticket to manual review so support staff verify uncertain cases safely.

## Live Links

| Service | Link |
|---|---|
| Website | [Open Website](https://ticketrouter-frontend-saj6.onrender.com) |
| Backend | [API Health](https://ticketrouter-api-i13s.onrender.com/health) |
| API Documentation | [Swagger](https://ticketrouter-api-i13s.onrender.com/docs) |
| MLflow | [View Experiments](https://sirish-ticketrouter-mlflow.onrender.com) |
| Model Performance | [View Results](https://ticketrouter-frontend-saj6.onrender.com/#/model-performance) |
| Monitoring | [View Workflow](https://github.com/ysirishchandra-lgtm/TicketRouter/actions/workflows/monitor.yml) |

## What It Does

- Creates customer support tickets.
- Predicts the correct support team across six categories.
- Sends low-confidence predictions for manual review.
- Shows live support tickets and summary charts.
- Displays offline test confusion matrix and model comparisons.
- Tracks historical training experiments and data drift reports.

## Project Results

| Metric | Result |
|---|---|
| Total tickets | 21,283 |
| Test tickets | 4,257 |
| FastText accuracy | 55.25% |
| FastText macro F1 | 53.31% |
| MLflow runs | 6 |
| Automated tests | 14 passed |

## Project Files

- [Original Source](original_source/README.md)
- [Our Implementation](our_implementation/CHANGE_SUMMARY.md)
- [Colab Notebooks](notebooks/README.md)
- [Experiment Results](experiment_results/README.md)
- [Screenshots](screenshots/README.md)
- [Documentation](documentation/README.md)
- [Final Report](FINAL_PROJECT_REPORT.md)

## Technologies

Python, FastAPI, React, PyTorch, DVC, MLflow, Docker, GitHub Actions, Render, and Evidently.

## Credits

Original project source: [instructor repository](https://github.com/scott2srikanth1/ticketrouter) pinned at base commit `3611628`.

Implementation, Colab experiments, automated testing fixes, CI/CD fixes, Docker deployment, live read-only MLflow service, confusion matrix evaluation, and Model Performance dashboard: Sirish Chandra Yellanki.
