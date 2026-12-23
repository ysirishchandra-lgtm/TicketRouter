# TicketRouter — Part 7 Evidently Monitoring Guide (Steps 30–34)

This guide documents how TicketRouter monitors production input and prediction distributions using **Evidently AI `0.7.23`**, **Google Colab**, and **GitHub Actions** against the deployed Render backend (`https://ticketrouter-api-i13s.onrender.com`).

---

## 1. Execution Environments

- **Google Colab (`TicketRouter_Part7.ipynb`)**: Runs interactive verification for Steps 30–34 in `/content/ticketrouter` (free CPU runtime).
- **Render Web Service (`ticketrouter-api-i13s.onrender.com`)**: Serves `GET /health` and `GET /api/tickets` containing live ticket subjects, descriptions, and predicted queues.
- **GitHub Actions (`.github/workflows/monitor.yml`)**: Runs scheduled daily monitoring (`cron: "30 2 * * *"` -> `02:30 UTC` / `08:00 AM IST`) and manual `workflow_dispatch` checks on `ubuntu-latest`, publishing `GITHUB_STEP_SUMMARY` tables and `reports/` artifacts.

---

## 2. Privacy-Safe Monitoring Baseline (`reference_monitoring.csv`)

Instead of committing raw customer complaint descriptions into Git, `reference_monitoring.csv` stores **17,026** privacy-conscious rows with 3 aggregate columns:
- `text_length` (`float64`): character count of the combined ticket text
- `word_count` (`float64`): whitespace-delimited word count
- `queue` (`object` / categorical): predicted/training support queue across the 6 TicketRouter queues

`src/monitor.py` dynamically computes the same `text_length`, `word_count`, and `queue` features from `GET /api/tickets` via `build_monitoring_features()` so training reference and production data share an identical schema.

---

## 3. Dependency & API Configuration

1. **Pinned Monitoring Stack (`requirements-monitor.txt`)**:
   - `pandas>=2.2,<3.0` (`2.2.3` in Colab)
   - `requests>=2.31` (`2.34.2` in Colab)
   - `evidently==0.7.23`
2. **Environment Variable Used by `src/monitor.py`**:
   ```python
   API_URL = os.getenv(
       "TICKETROUTER_API_URL",
       "https://ticketrouter-api.onrender.com/api/tickets"
   )
   ```
   Because `fetch_production_tickets()` calls `requests.get(API_URL, timeout=60)` directly, `TICKETROUTER_API_URL` must point to the full endpoint:
   `https://ticketrouter-api-i13s.onrender.com/api/tickets`.
3. **Explicit Evidently Schema (`DataDefinition`)**:
   With `evidently==0.7.23`, passing raw pandas DataFrames without `DataDefinition` caused Evidently to classify multi-word `queue` labels (such as `"Billing and Payments"`) as free-form `Text` (`roc_auc_domain_classifier`), crashing on small samples (`ValueError: The number of classes has to be greater than one; got 1 class`). Declaring:
   ```python
   data_definition = DataDefinition(
       numerical_columns=["text_length", "word_count"],
       categorical_columns=["queue"],
   )
   ```
   with `Dataset.from_pandas(..., data_definition=data_definition)` selects **normed Wasserstein distance** for `text_length`/`word_count` and **Jensen-Shannon distance** for `queue`.

---

## 4. Interpreting Evidently Drift Output (Viva Key Points)

- **What Data Drift Means**: Statistical distance (`drift_score > 0.10` per feature, `drift_share >= 0.50` dataset threshold) shows that current ticket lengths or predicted queues differ from the `17,026`-row training reference distribution.
- **Data Drift Does NOT Automatically Mean Accuracy Dropped**: Model accuracy, precision, recall, and macro-F1 cannot be measured without **ground-truth human labels or agent reassignments**.
- **Small Sample Warning (`current_records = 2`)**: Running monitoring on 2 short synthetic test tickets validates pipeline connectivity, report serialization, and workflow scheduling—it is not enough volume for real statistical production conclusions.
- **Render Free-Tier Ephemeral SQLite Limitation**: After ~15 minutes of inactivity, Render's free container spins down and resets `/app/ticketrouter.db`. If a future daily `cron` run wakes up an empty backend (`count == 0`), `fetch_production_tickets()` raises `RuntimeError("No production tickets available.")` until new tickets arrive. Also, GitHub Actions `schedule` cron triggers can be queued/delayed slightly during peak UTC hours.
