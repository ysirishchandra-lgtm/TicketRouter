<p align="center">
  <img src="assets/branding/github-banner.png" alt="TicketRouter AI-Powered Customer Support Ticket Routing Banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/ysirishchandra-lgtm/TicketRouter/actions/workflows/ci.yml"><img src="https://github.com/ysirishchandra-lgtm/TicketRouter/actions/workflows/ci.yml/badge.svg" alt="TicketRouter CI" /></a>
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.11" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat&logo=react&logoColor=black" alt="React 19" />
  <img src="https://img.shields.io/badge/Docker-GHCR-2496ED?style=flat&logo=docker&logoColor=white" alt="Docker GHCR" />
</p>

# TicketRouter

TicketRouter is an AI system that reads customer complaints and sends them to the correct support team. It predicts across six support queues using PyTorch FastText and serves real-time decisions through FastAPI and React. Tickets with prediction confidence below 0.60 are automatically escalated for manual human review. Offline model evaluation, read-only MLflow experiment tracking, automated testing, and scheduled Evidently monitoring keep quality transparent without slowing down live customer requests.

## Live Project

| Service | Link |
|---|---|
| Website | [Open Website](https://ticketrouter-frontend-saj6.onrender.com) |
| Model Performance | [View Confusion Matrix](https://ticketrouter-frontend-saj6.onrender.com/#/model-performance) |
| MLflow | [View Experiments](https://sirish-ticketrouter-mlflow.onrender.com) |
| API | [Swagger Documentation](https://ticketrouter-api-i13s.onrender.com/docs) |
| Monitoring | [View Workflow](https://github.com/ysirishchandra-lgtm/TicketRouter/actions/workflows/monitor.yml) |

## System Architecture

<p align="center">
  <img src="assets/architecture/system-architecture-horizontal.png" alt="TicketRouter Live Inference and Offline MLOps System Architecture" width="100%" />
</p>

<p align="center">
  <a href="documentation/architecture/system_architecture.md">View all architecture diagrams</a>
</p>

## Model Results

| Metric | Result |
|---|---:|
| Total tickets | 21,283 |
| Test tickets | 4,257 |
| Accuracy | 55.25% |
| Macro F1-score | 53.31% |
| Automated tests | 14 passed |
| MLflow experiments | 6 |

## Explore the Project

Use the structured folders below to review the original baseline, student engineering changes, Colab experiments, model results, visual evidence, and complete documentation.

| Folder | Contains |
|---|---|
| [Original Source](original_source/README.md) | Instructor's original project (`3611628`) |
| [Our Implementation](our_implementation/CHANGE_SUMMARY.md) | Our changes and additions |
| [Colab Notebooks](notebooks/README.md) | All eight lab parts and additional work |
| [Experiment Results](experiment_results/README.md) | Model metrics and confusion matrix |
| [Screenshots](screenshots/README.md) | Actual project evidence |
| [Documentation](documentation/README.md) | Guides and final report |

## Credits

Original project: [Instructor repository](https://github.com/scott2srikanth1/ticketrouter) (pinned at `3611628`).

Project implementation, Colab experiments, deployment, monitoring, and Model Performance features: Sirish Chandra Yellanki.
