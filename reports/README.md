# Reports Index

Curated archive of verified monitoring, automated testing, and deployment reports. *(Transient root outputs written directly by `python -m src.monitor` to `reports/monitoring_status_*.json` and `reports/drift_report_*.html` remain excluded by `.gitignore`.)*

## Categories

- [**Monitoring (`reports/monitoring/`)**](monitoring/):
  - [monitoring_status_20261223_142647.json](monitoring/monitoring_status_20261223_142647.json) & [drift_report_20261223_142647.html](monitoring/drift_report_20261223_142647.html) — Preserved GitHub Actions Run #2 (`51355672312`) Evidently `0.7.23` data drift outputs (`17,026` baseline vs `2` synthetic production tickets, `3/3` drifted).
  - [MONITORING_RESULTS.md](monitoring/MONITORING_RESULTS.md) — Part 7 monitoring interpretation and schedule verification (`cron: "30 2 * * *"` = `02:30 UTC` / `08:00 AM IST`).
- [**Automated Testing (`reports/testing/`)**](testing/):
  - [AUTOMATED_TEST_RESULTS.md](testing/AUTOMATED_TEST_RESULTS.md) — Original `11`-test suite results (`5` unit + `6` API integration) plus added evaluation & MLflow security tests.
- [**Deployment (`reports/deployment/`)**](deployment/):
  - [DEPLOYMENT_RESULTS.md](deployment/DEPLOYMENT_RESULTS.md) — Docker Desktop, GHCR, and Render Free tier verification evidence.
