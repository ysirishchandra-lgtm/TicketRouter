# TicketRouter — Source Attribution & License Compliance

This project preserves clear separation between the instructor-provided baseline repository, external open dataset/libraries, and student-implemented contributions.

---

## 1. Original Instructor Source

- **Repository**: https://github.com/scott2srikanth1/ticketrouter
- **Author / Maintainer**: `scott2srikanth1`
- **Pinned Base Commit**: `3611628bc1ecdb41c980941c1015015a6ef9b8a7` (`Add HTTPX dependency for API integration tests`)
- **Upstream License Status**: No SPDX `LICENSE` file is declared in commit `3611628` (`license: null` via GitHub API). Original commits and `upstream` remote (`pushurl = no_push`) are preserved in Git history; [original_source/SOURCE_REFERENCE.md](../../original_source/SOURCE_REFERENCE.md) records the complete 72-file SHA manifest and `git archive` retrieval procedure without claiming ownership or redistributing an unauthorized separate source mirror.

---

## 2. Dataset & Trained Model Weights Attribution

- **Dataset**: [`Tobi-Bueck/customer-support-tickets`](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets) (`doi:10.57967/hf/6184`)
- **Dataset License**: **CC-BY-NC-4.0** (Creative Commons Attribution-NonCommercial 4.0 International)
- **Usage Scope**: All prepared splits, training experiments (`mlflow_run_id: 5d633ed9f5aa41cf964dc39866490364`), public GHCR inference container (`ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`), GitHub Release archive (`model-v1.0.0` / `ticketrouter-model-v1.zip`), and hosted student demo strictly follow non-commercial academic/educational evaluation with attribution.

---

## 3. Open-Source Software & Frontend Notices

- Python stack: `PyTorch` (BSD-3-Clause), `FastAPI` (MIT), `Uvicorn` (BSD-3-Clause), `scikit-learn` (BSD-3-Clause), `pandas` (BSD-3-Clause), `MLflow` (`3.19.0`, Apache-2.0), `DVC` (Apache-2.0), `Evidently` (`0.7.23`, Apache-2.0), `pytest` (MIT), `HTTPX` (BSD-3-Clause).
- Frontend stack: `React` (`19.3.1`, MIT), `Vite` (`8.4.3`, MIT), `Recharts` (MIT), `Lucide` (ISC), `Axios` (MIT), `Oxlint` (MIT). Template attribution in [frontend/README.md](../../frontend/README.md) is preserved intact.
