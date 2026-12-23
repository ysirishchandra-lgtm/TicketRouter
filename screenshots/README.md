# TicketRouter — Visual Evidence & Screenshot Gallery

Genuine execution screenshots captured across Google Colab, Render live cloud deployments, Swagger API documentation, MLflow telemetry, GitHub Actions CI/CD, and Evidently monitoring.

---

## 1. Live Web Application & Customer Intake (`frontend/`)

<table>
  <tr>
    <td align="center"><b>Live Customer Ticket Creation (`TKT-000001`)</b></td>
    <td align="center"><b>Manager Overview Dashboard</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="frontend/live_ticket_submit.png" alt="Ticket Creation" width="100%" /></td>
    <td width="50%"><img src="frontend/live_homepage_manager_dashboard.png" alt="Manager Dashboard" width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Persisted All Tickets View</b></td>
    <td align="center"><b>Live Render Swagger OpenAPI Docs (`backend/`)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="frontend/live_all_tickets.png" alt="All Tickets" width="100%" /></td>
    <td width="50%"><img src="backend/part8_render_swagger_api.png" alt="Swagger API Docs" width="100%" /></td>
  </tr>
</table>

---

## 2. Interactive Model Performance & Confusion Matrix (`model_performance/`)

<table>
  <tr>
    <td align="center"><b>Interactive 6&times;6 Matrix — Raw Counts</b></td>
    <td align="center"><b>Interactive 6&times;6 Matrix — Percentages (%)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="model_performance/live_model_performance_counts.png" alt="Confusion Matrix Counts" width="100%" /></td>
    <td width="50%"><img src="model_performance/live_model_performance_percentages.png" alt="Confusion Matrix Percentages" width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Model Comparison &amp; Error Analysis</b></td>
    <td align="center"><b>Mobile (`390&times;844`) Zero-Overflow View</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="model_performance/live_model_performance_comparison_errors.png" alt="Comparison and Errors" width="100%" /></td>
    <td width="50%"><img src="model_performance/live_model_performance_mobile.png" alt="Mobile Model Performance" width="100%" /></td>
  </tr>
</table>

---

## 3. Read-Only MLflow Cloud Dashboard (`mlflow/`)

<table>
  <tr>
    <td align="center"><b>All 6 Preserved Training Runs (`sirish-ticketrouter-mlflow`)</b></td>
    <td align="center"><b>FastText SVG Epoch Metric Curves (`5d633ed9...`)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="mlflow/mlflow_live_6runs.png" alt="MLflow 6 Runs" width="100%" /></td>
    <td width="50%"><img src="mlflow/mlflow_live_fasttext_charts.png" alt="FastText Metric Charts" width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Side-by-Side Run Comparison Metrics</b></td>
    <td align="center"><b>Fail-Closed Write Mutation Guard (`HTTP 403`)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="mlflow/mlflow_live_compare_metrics.png" alt="MLflow Comparison" width="100%" /></td>
    <td width="50%"><img src="mlflow/mlflow_live_security_verify.png" alt="MLflow Security Verification" width="100%" /></td>
  </tr>
</table>

---

## 4. CI/CD, Container Publishing & Evidently Monitoring (`ci_cd/`, `monitoring/`)

<table>
  <tr>
    <td align="center"><b>Green 3-Job GitHub Actions CI (`main`)</b></td>
    <td align="center"><b>Scheduled Evidently Monitoring Run (`51355672312`)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="ci_cd/live_github_actions_ci_green.png" alt="GitHub Actions Green" width="100%" /></td>
    <td width="50%"><img src="monitoring/part7_actions_monitor_summary.png" alt="Monitoring Workflow" width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Evidently HTML Drift Summary</b></td>
    <td align="center"><b>Evidently Feature Drift Distribution</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="monitoring/part7_evidently_html_summary.png" alt="Evidently Summary" width="100%" /></td>
    <td width="50%"><img src="monitoring/part7_evidently_html_chart.png" alt="Evidently Charts" width="100%" /></td>
  </tr>
</table>

---

## All Evidence Folders

- `frontend/` (`9` screenshots) &bull; `backend/` (`4` screenshots) &bull; `model_performance/` (`6` desktop/mobile/tablet screenshots)
- `mlflow/` (`11` live & local screenshots) &bull; `monitoring/` (`8` screenshots) &bull; `ci_cd/` (`12` screenshots) &bull; `deployment/` (`2` Render dashboard screenshots)
