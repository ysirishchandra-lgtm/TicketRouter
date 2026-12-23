# Original Instructor Source Attribution

- **Instructor GitHub Repository**: https://github.com/scott2srikanth1/ticketrouter
- **Original Base Commit SHA Preserved**: `3611628bc1ecdb41c980941c1015015a6ef9b8a7` (`Add HTTPX dependency for API integration tests`)
- **Upstream Remote Configuration**: `upstream` (`https://github.com/scott2srikanth1/ticketrouter.git`, `pushurl = no_push`)

---

## 1. Purpose & Ownership

The base commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7` contains the complete starter engineering codebase provided by the instructor for the **TicketRouter FDE + MLOps** academic lab series, covering:
- Dataset preparation pipeline (`src/prepare.py`, `Tobi-Bueck/customer-support-tickets` loader)
- Classical TF-IDF + Logistic Regression baseline (`src/baseline.py`)
- PyTorch EmbeddingBag FastText architecture & hashed bigram featurization (`src/model.py`, `src/features.py`, `src/train.py`, `src/tracking.py`)
- DVC pipeline definition (`dvc.yaml`, `dvc.lock`, `params.yaml`, `.dvc/config`)
- FastAPI inference service & SQLite ticket storage (`app/main.py`, `app/predictor.py`, `app/database.py`)
- React + Vite customer, agent, and manager workspace (`frontend/`)
- Unit tests, API integration tests, Dockerfile, CI/CD workflow, and Evidently drift monitoring starter (`tests/`, `Dockerfile`, `.github/workflows/{ci,monitor}.yml`, `src/monitor.py`, `reference_monitoring.csv`)

All original files at commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7` remain authored and owned by the upstream repository owner (`scott2srikanth1`). Student-authored work never claims ownership of any inherited starter file.

---

## 2. Applicable License & Redistribution Policy

- **Upstream Repository License**: Querying `https://api.github.com/repos/scott2srikanth1/ticketrouter` and inspecting commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7` shows **no explicit open-source SPDX `LICENSE` file** (`license: null`). Under copyright conventions, redistribution permissions for standalone full-source re-packaging are therefore unstated/unclear.
- **How Original Source Is Preserved**: Rather than duplicating an unauthorized copy under `original_source/instructor_source/`, this repository preserves the **exact immutable Git commit history** from `scott2srikanth1/ticketrouter` (`3611628bc1ecdb41c980941c1015015a6ef9b8a7` and earlier commits) and documents exact retrieval instructions and the 72-file blob manifest in [SOURCE_REFERENCE.md](SOURCE_REFERENCE.md).
- **Dataset & Model Attribution**: Customer ticket datasets retrieved at runtime come from [`Tobi-Bueck/customer-support-tickets`](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets) (`doi:10.57967/hf/6184`), licensed under **CC-BY-NC-4.0** (Attribution-NonCommercial 4.0 International). Frontend starter template notices in `frontend/README.md` are retained intact.

---

## 3. How to Retrieve the Exact Original Instructor Version

Because the upstream Git history is preserved intact in this repository and linked via `upstream`, any evaluator can inspect or export the unmodified instructor codebase at commit `3611628bc1ecdb41c980941c1015015a6ef9b8a7` directly:

```bash
# 1. Verify upstream commit exists in local/student clone history
git log --oneline 3611628bc1ecdb41c980941c1015015a6ef9b8a7 -n 5

# 2. Fetch upstream reference safely (push disabled via no_push)
git fetch upstream

# 3. Export an exact clean ZIP archive of all 72 original files (non-destructive)
git archive --format=zip --prefix=instructor_source/ 3611628bc1ecdb41c980941c1015015a6ef9b8a7 -o instructor_source.zip

# 4. View exact diff between instructor base and student submission
git diff --stat 3611628bc1ecdb41c980941c1015015a6ef9b8a7..HEAD
```

---

## 4. Summary of Differences Between Original Source & Student Work

Out of **72** original inherited files at `3611628bc1ecdb41c980941c1015015a6ef9b8a7`, **67 files remain byte-for-byte unchanged**, and **5 starter files** received targeted engineering fixes (documented in [../our_implementation/CHANGE_SUMMARY.md](../our_implementation/CHANGE_SUMMARY.md)):
1. `tests/test_api.py`: Added `monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)` so FastAPI lifespan tests run without `/models` on CI/clean machines (`353e09b`).
2. `frontend/vite.config.js`: Configured `server.proxy` routes for Colab same-origin preview (`192d1db`).
3. `.github/workflows/ci.yml`: Normalized lowercase GHCR repository names via `${GITHUB_REPOSITORY,,}` (`d71de02`).
4. `.github/workflows/monitor.yml`: Configured `TICKETROUTER_API_URL` to our deployed Render backend while preserving `cron: "30 2 * * *"` (`0f4ca52`).
5. `src/monitor.py`: Added explicit Evidently `0.7.23` `DataDefinition` column typing for numerical vs categorical monitoring columns (`baa3cca`).

Additional student-built deliverables (the 8 lab Colab notebooks, MLflow deployment suite & cloud dashboard, confusion matrix evaluation & Model Performance React page, GitHub Release `model-v1.0.0`, Render deployments, monitoring reports, viva guides, and project documentation) are tracked separately in [../our_implementation/](../our_implementation/) and [../CONTRIBUTIONS.md](../documentation/attribution/contributions.md).
