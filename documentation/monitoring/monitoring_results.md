# TicketRouter — Part 7 Monitoring Verification Results (Steps 30–34)

**Verification Date**: 2026-12-23  
**Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  

---

## 1. Step 30 — Dependency Verification (Google Colab)

Executed `TicketRouter_Part7.ipynb` (`[13]`–`[14]`):
- **Evidently**: `0.7.23` (`evidently==0.7.23`)
- **Pandas**: `2.2.3` (`< 3.0`)
- **Requests**: `2.34.2`

---

## 2. Step 31 — Reference Baseline Inspection (`reference_monitoring.csv`)

- **Rows**: `17,026`
- **Columns & Dtypes**: `text_length` (`float64`), `word_count` (`float64`), `queue` (`object`)
- **Missing Values**: `0` across all 3 columns
- **Numeric Summary**:
  - `text_length`: mean `417.66`, std `207.77`, min `4.00`, median `413.00`, max `1825.00`
  - `word_count`: mean `61.54`, std `32.06`, min `1.00`, median `61.00`, max `276.00`
- **Queue Distribution**:
  - `Technical Support`: `5,486`
  - `Product Support`: `3,543`
  - `Customer Service`: `2,856`
  - `IT Support`: `2,266`
  - `Billing and Payments`: `1,936`
  - `Returns and Exchanges`: `939`

---

## 3. Step 32 — Deployed Backend Inspection (`https://ticketrouter-api-i13s.onrender.com`)

- **Health Check (`GET /health`)**: HTTP `200`, `{"status": "healthy", "service": "TicketRouter", "model_loaded": true}`.
- **Available Production Tickets (`GET /api/tickets`)**: `count = 2` (synthetic test records created cleanly after free-tier spin-down):
  - `TKT-000001` (`Monitoring Test User 1`, `monitor.test1@example.com`): `predicted=Billing and Payments`, `confidence=1.0`, `assigned=Billing and Payments`, `needs_review=False`
  - `TKT-000002` (`Monitoring Test User 2`, `monitor.test2@example.com`): `predicted=Product Support`, `confidence=0.8931`, `assigned=Product Support`, `needs_review=False`

---

## 4. Step 33 — Evidently Monitoring Execution (Colab & Local Visualization Inspection)

Ran `python -m src.monitor` with `TICKETROUTER_API_URL=https://ticketrouter-api-i13s.onrender.com/api/tickets`:

- **Colab Output (`2026-12-23T14:32:01.298386+00:00`)**:
  - `status`: `DRIFT DETECTED` (`reference_records: 17026`, `current_records: 2`, `total_columns: 3`, `drifted_columns: 3`, `drift_share: 1.0`)
  - `text_length`: `Wasserstein distance (normed)`, score `1.479828739866885`, threshold `0.1`, `drift_detected: true`
  - `word_count`: `Wasserstein distance (normed)`, score `1.4317937193253216`, threshold `0.1`, `drift_detected: true`
  - `queue`: `Jensen-Shannon distance`, score `0.5759020758118738`, threshold `0.1`, `drift_detected: true`
  - Files generated in Colab `/content/ticketrouter/reports/`: `monitoring_status_20261223_143201.json` (`775` bytes) and `drift_report_20261223_143201.html` (`3.58M` / `3.6M`).
- **Interpretation**: All 3 features exceeded `0.10` because comparing 2 short synthetic test tickets (~110 chars, 2 queues) against 17,026 historical tickets (~418 chars mean, 6 queues) triggers mathematical distance shifts. This validates end-to-end monitoring execution; it does **not** prove degraded model accuracy, which requires verified ground-truth labels.

---

## 5. Step 34 — GitHub Actions Scheduled Monitoring (`.github/workflows/monitor.yml`)

- **Configured Schedule**: `cron: "30 2 * * *"` (`02:30 UTC` / `08:00 AM IST` daily) + `workflow_dispatch` (daily cron is configured and has not yet triggered on a wall-clock day rollover).
- **Run #1 (`51354551564`, commit `0f4ca52`)**: `completed` / **`failure`** (`1m 4s` total, `54s` job) — failed at `Run Evidently monitoring` with `ValueError: The number of classes has to be greater than one; got 1 class` inside Evidently's `roc_auc_domain_classifier` because `queue` was auto-inferred as `Text`.
- **Run #2 (`51355672312`, commit `baa3cca`)**: `completed` / **`success`** (`57s` total, `49s` job, `4s` monitoring step) — `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51355672312`
  - **Step Summary Table (`GITHUB_STEP_SUMMARY`)**:
    - `Status: DRIFT DETECTED` (`Reference records: 17026`, `Current records: 2`, `Drifted columns: 3/3`, `Drift share: 100.00%`)
    - `text_length`: `1.4798` (`0.10`, `Yes`)
    - `word_count`: `1.4318` (`0.10`, `Yes`)
    - `queue`: `0.5759` (`0.10`, `Yes`)
  - **Uploaded & Downloaded Artifact**: `ticketrouter-evidently-2` (`1,177,148` bytes / `1.12 MB`, SHA-256 `25F74F1A7D09020144FAA0DCDDEC6DCF5AE438E68DDA7F3478AA94D879C4DCD3`), extracted into gitignored `reports/`:
    - [reports/monitoring_status_20261223_142647.json](../../reports/monitoring_status_20261223_142647.json) (`775` bytes, timestamp `2026-12-23T14:26:47.178400+00:00`)
    - [reports/drift_report_20261223_142647.html](../../reports/drift_report_20261223_142647.html) (`3,756,823` bytes; rendered HTML inspected cleanly in browser with zero console errors, displaying `Dataset Drift is detected`, `6` inline mini-histograms, and interactive Plotly `DATA DRIFT` / `DATA DISTRIBUTION` charts).

---

## 6. Screenshot Evidence Index

- [part7_actions_run1_failure.png](../../screenshots/monitoring/part7_actions_run1_failure.png) — Run #1 (`51354551564`) failure reproduced before `DataDefinition` fix
- [part7_actions_workflow_runs.png](../../screenshots/monitoring/part7_actions_workflow_runs.png) — Actions workflow run history showing `#2` green (`57s`) vs `#1` failure
- [part7_actions_run2_header.png](../../screenshots/monitoring/part7_actions_run2_header.png) — Run #2 (`51355672312`) `Success` header (`baa3cca`, `Artifacts: 1`)
- [part7_actions_run2_overview.png](../../screenshots/monitoring/part7_actions_run2_overview.png) — Run #2 `GITHUB_STEP_SUMMARY` drift table
- [part7_actions_monitor_summary.png](../../screenshots/monitoring/part7_actions_monitor_summary.png) — Run #2 Summary table + `ticketrouter-evidently-2` (`1.12 MB`) artifact
- [part7_colab_executed.png](../../screenshots/monitoring/part7_colab_executed.png) — Executed `TicketRouter_Part7.ipynb` in Colab with `reports/` files created
- [part7_evidently_html_summary.png](../../screenshots/monitoring/part7_evidently_html_summary.png) — Rendered Evidently HTML `Dataset Drift` & 3-feature `Data Drift Summary` dashboard
- [part7_evidently_html_chart.png](../../screenshots/monitoring/part7_evidently_html_chart.png) — Expanded Plotly `text_length` `DATA DRIFT` (`mean +/- 1std`) visualization
