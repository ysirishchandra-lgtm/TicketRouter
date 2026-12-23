# Part 7 Progress Tracker — Evidently Monitoring & Scheduled GitHub Actions (Steps 30–34)

**Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Local Workspace**: `C:\Users\User\Desktop\TicketRouter`  
**Execution Date**: 2026-12-23  
**Status**: **COMPLETED & VERIFIED**

---

## Step-by-Step Checklist

| Step | Task | Environment | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **Step 30** | Install `requirements-monitor.txt` & verify versions | Google Colab | **DONE** | `Evidently: 0.7.23`, `Pandas: 2.2.3`, `Requests: 2.34.2` |
| **Step 31** | Inspect privacy-safe baseline `reference_monitoring.csv` | Google Colab | **DONE** | `17,026` rows, columns `['text_length', 'word_count', 'queue']`, `0` missing values, 6-queue counts verified |
| **Step 32** | Verify deployed Render backend health & ticket records | Google Colab | **DONE** | `https://ticketrouter-api-i13s.onrender.com/health` HTTP `200` (`model_loaded: true`); `/api/tickets` `count: 2` (`Monitoring Test User 1` & `2`) |
| **Step 33** | Diagnose column-typing bug, run `python -m src.monitor`, inspect reports | Colab + Local Browser | **DONE** | Fixed `src/monitor.py` (`baa3cca` `DataDefinition`); Colab + CI produced `monitoring_status_*.json` (`775` B) & `drift_report_*.html` (`3.6M`); HTML dashboard & Plotly plots verified |
| **Step 34** | Configure `monitor.yml`, run `workflow_dispatch`, verify summary & artifact | GitHub Actions | **DONE** | Run #1 (`51354551564`) reproduced bug; Run #2 (`51355672312`, `baa3cca`) **Success** (`57s`), artifact `ticketrouter-evidently-2` (`1.12 MB`, SHA-256 `25f74f1a...`) downloaded & extracted to gitignored `reports/` |
| **Notebook & Docs** | Save executed `TicketRouter_Part7.ipynb`, screenshots, docs & push | Local Git + GitHub | **DONE** | [TicketRouter_Part7.ipynb](../../notebooks/07_Monitoring/TicketRouter_Part7.ipynb) (`34,613` B, all 7 cell outputs), `8` Part 7 screenshots in `docs/evidence/` |

---

## Key Architecture & Attribution Notes

- **Modified Source/Workflow Files (Tracked Separately)**:
  - `.github/workflows/monitor.yml` (`0f4ca52`): Configured `TICKETROUTER_API_URL: https://ticketrouter-api-i13s.onrender.com/api/tickets` while preserving `cron: "30 2 * * *"` (`02:30 UTC` / `08:00 AM IST`) and `workflow_dispatch`.
  - `src/monitor.py` (`baa3cca`): Added explicit `DataDefinition(numerical_columns=["text_length", "word_count"], categorical_columns=["queue"])` + `Dataset.from_pandas(...)` so Evidently `0.7.23` treats `queue` as categorical rather than free-form text.
- **Separate CI Blocker Preserved**: `TicketRouter CI` (`.github/workflows/ci.yml`) `Build and publish Docker image` remains pending on optional GitHub Release `model-v1.0.0`, independent of `monitor.yml`.
