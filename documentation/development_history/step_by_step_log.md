# TicketRouter — Step-by-Step Execution Log (Parts 1 to 7)

Repository (`origin`): https://github.com/ysirishchandra-lgtm/TicketRouter  
Upstream Reference (`upstream`): https://github.com/scott2srikanth1/ticketrouter (`no_push` enabled)

---

## Part 1 — Initialization & ML Pipeline (Steps 1–12)

1. Inspected empty local workspace `C:\Users\User\Desktop\TicketRouter` and verified Git `2.56.1.windows.2` (`ysirishchandra-lgtm`).
2. Cloned `scott2srikanth1/ticketrouter.git` preserving original commit history (`3611628` and tag `model-v1.0.0`), configured `origin` and push-protected `upstream`.
3. Created [TicketRouter_Part1.ipynb](../../notebooks/01_Model_Training/TicketRouter_Part1.ipynb) (`08dada2`) and [docs/ANTIGRAVITY_COLAB_WORKFLOW.md](../implementation/colab_workflow.md).
4. **User Completed & Confirmed Part 1**: Trained model artifacts verified in Drive DVC manifest `/content/drive/MyDrive/ticketrouter-dvc/files/md5/8c/ef1d232fe38ac7feb5b04fe1165712.dir` (`config.json` 407 B, `model.pt` 40,890,895 B, `featurizer.json` 77,133 B, `weights.npz` 40,889,592 B; `mlflow_run_id: 5d633ed9f5aa41cf964dc39866490364`).

---

## Part 2 — FastAPI Model Serving (Steps 13–16)

1. Created [TicketRouter_Part2.ipynb](../../notebooks/02_FastAPI/TicketRouter_Part2.ipynb) (`474ebba`).
2. Executed in Colab and saved by user (`7fe873b`):
   - **Phase 0**: Restored the 4 Part 1 artifacts from Drive DVC manifest `8c/ef1d232fe38ac7feb5b04fe1165712.dir`.
   - **Step 13**: Verified `fastapi 0.168.1`, `uvicorn 0.58.0`, `pydantic 2.14.4`, `numpy 2.4.6`, `torch 2.14.1+cpu`, `httpx 0.29.0`, `pytest 9.2.0`.
   - **Step 14**: Started Uvicorn PID `2936` on `0.0.0.0:8000`; `GET /health` returned `200` (`model_loaded: True`).
   - **Step 15**: Verified `/docs` (`200`), `/openapi.json` (`200`), created `TKT-000001`–`TKT-000007`, and verified SQLite rows in `ticketrouter.db`.
   - **Step 16**: Tested `CONFIDENCE_THRESHOLD = 0.6` (`5` auto-routed, `3` `Manual Review` across `TKT-000001`–`TKT-000008`, plus controlled boundary checks `0.5999` vs `0.6000`).

---

## Part 3 — React Frontend Integration (Steps 17–18)

1. Updated [frontend/vite.config.js](../../frontend/vite.config.js) (`192d1db`) with `server.proxy` for `/api`, `/health`, `/docs`, `/openapi.json` → `http://127.0.0.1:8000` to support Colab same-origin preview.
2. Created [TicketRouter_Part3.ipynb](../../notebooks/03_Frontend/TicketRouter_Part3.ipynb); executed in Colab and saved by user (`9962888`) — verified Node `v22.23.5`, `npm 11.21.3`, `npm ci`, `npm run lint` (`0` errors), FastAPI `/health` `200`, Vite `5173` `200`, proxy `/health` `200`, and user confirmed Part 3 completed.

---

## Part 4 — Automated Testing (Steps 19–23)

1. Created [PART_3_PROGRESS.md](part_3_progress.md) and [TicketRouter_Part4.ipynb](../../notebooks/04_Automated_Testing/TicketRouter_Part4.ipynb) (`93033e8`).
2. **Initial Run**: Executed `python -m pytest -v` on `93033e8` in Colab -> `5 passed, 6 errors in 4.23s` (`FileNotFoundError: .../models/config.json` during `tests/test_api.py` `TestClient(app)` lifespan startup); CI run `51299525119` `Backend validation` also failed for the same root cause.
3. **Fix Applied (`353e09b`)**: Added `monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)` inside `client` fixture in [tests/test_api.py](../../tests/test_api.py) before entering `TestClient(app)` while keeping post-startup `app.state.predictor = MockPredictor()`.
4. **Colab Verification of `353e09b`**:
   - Cell 1 (Setup): Fast-forwarded `/content/ticketrouter` to `353e09b`; confirmed `torch 2.14.1+cpu`, `fastapi 0.168.1`, `httpx 0.29.0`, `pytest 9.2.0`.
   - Cell 2 (Step 19): `!python -m pytest tests/test_features_model.py -v` → **`5 passed in 1.94s`**.
   - Cell 3 (Step 20): `!python -m pytest tests/test_api.py -v` → **`6 passed in 4.00s`**.
   - Cell 4 (Step 21): `!python -m pytest -v` → **`11 passed in 3.03s`** (`0` warnings).
   - Cell 5 (Step 22): Confirmed `models/` and `ticketrouter.db` both `False` in clean test workspace; verified fixture lifecycle.
   - Cell 6 (Step 23): `!python -m pip install "pytest>=8.0" "httpx>=0.27"`, `!python -m compileall -q app src`, `!python -m pytest -v` → **`11 passed in 2.86s`**.
5. **CI Verification**: Run `51300329004` (`353e09b`) completed with `Backend validation = success` and `Frontend validation = success` (`Build and publish Docker image = failure` pending Part 5/6 release).

---

## Part 5 — GitHub Actions CI/CD (Steps 24–26)

1. **Step 24 (Workflow Inspection)**: Inspected [.github/workflows/ci.yml](../../.github/workflows/ci.yml) and [Dockerfile](../../Dockerfile). Verified `backend-ci` (Python `3.11`, `requirements-serve.txt`, CPU `torch`, `pytest>=8.0`, `httpx>=0.27`, `compileall`, `pytest -v`, import check), `frontend-ci` (Node `22`, `npm ci`, `npm run lint`, `npm run build`), and `docker-build-push` (`needs: [backend-ci, frontend-ci]`, `push` to `main` only).
2. **Step 25 (CI Fix & Push — `d71de02`)**: Identified uppercase repository tag incompatibility (`ysirishchandra-lgtm/TicketRouter` -> GHCR requires lowercase), added `${GITHUB_REPOSITORY,,}` normalization step in [.github/workflows/ci.yml](../../.github/workflows/ci.yml), created [TicketRouter_Part5.ipynb](../../notebooks/05_CI_CD/TicketRouter_Part5.ipynb), and pushed to `origin/main` (`d71de02`).
3. **Colab Execution (`TicketRouter_Part5.ipynb`, cells `[5]`–`[8]`)**: Verified `.github/workflows/ci.yml` and `Dockerfile`; recovered Part 1 model from Drive manifest `8c/ef1d232fe38ac7feb5b04fe1165712.dir` and MLflow run `5d633ed9f5aa41cf964dc39866490364` (`val_accuracy=0.5437`, `best_val_macro_f1=0.5272`); built and smoke-tested `release/ticketrouter-model-v1.zip` (`37,842,028` bytes, SHA-256 `3189deb...`); confirmed release `model-v1.0.0` not yet published (`0` releases).
4. **Step 26 (GitHub Actions Verification — Run `51303711297`)**:
   - `Backend validation` (`158484979420`): **`success`** (`40s`, all 11 tests passed).
   - `Frontend validation` (`158484980039`): **`success`** (`15s`, `npm ci` + `lint` + `build` passed).
   - `Build and publish Docker image` (`158485466204`): waited for both validation jobs, failed cleanly at `Download production model release` because `model-v1.0.0` release is deferred to Part 6.

---

## Part 6 — Docker Desktop, GHCR & Hosted Render Deployment (Steps 27–29)

1. **Step 27.1–27.2 (Docker Desktop & Model Recovery)**: Verified Docker Engine `29.10.2` (`desktop-linux`, Compose `v5.8.1`), verified `C:\Users\User\Downloads\ticketrouter-model-v1.zip` (`37,842,028` bytes, SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`), and extracted `config.json`, `model.pt`, `featurizer.json` into gitignored `models/`.
2. **Step 27.3–27.4 (Local Container Build & Verification)**: Built `ticketrouter-api:v1.0.0` (`18d666a160a2`, `390MB` content / `1.72GB` disk) from [Dockerfile](../../Dockerfile) after resolving an initial CPU PyTorch wheel `ReadTimeoutError` on retry using cached base layers. Ran `ticketrouter-api` (`2c182eae26a1`, `127.0.0.1:8000->8000/tcp`) and verified `/health` (`200`, `model_loaded: true`), `/docs` (`200`), and synthetic `TKT-000001` (`Billing and Payments`, `confidence: 1.0`, `model_version: 5d633ed9f5aa41cf964dc39866490364`).
3. **Step 27.5 (GHCR Publishing & Release/CI Status)**: Tagged and pushed `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` and `:latest` (`sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`); changed GHCR package visibility to **Public** and verified anonymous `HTTP 200` pull. Recorded that GitHub Release `model-v1.0.0` remains unpublished (`0` releases) and CI runs `51310253630` & `51349380518` passed `Backend` + `Frontend` while failing on `Build and publish Docker image`.
4. **Step 28 (Render Free Web Service)**: Deployed `ticketrouter-api` (`srv-dclt0rm1egvs73d6d50g`, `Free` `$0/mo`, `PORT=10000`) from public `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` at `https://ticketrouter-api-i13s.onrender.com`; verified `/health` (`200`, `model_loaded: true`) and `/docs` (`200`).
5. **Step 29 (Render Free Static Site, CORS & E2E)**: Deployed `ticketrouter-frontend` (`srv-dclt22vlot8c738fvq9g`, `Free` `$0/mo`, `VITE_API_BASE_URL=https://ticketrouter-api-i13s.onrender.com`) at `https://ticketrouter-frontend-saj6.onrender.com`; configured `TICKETROUTER_CORS_ORIGINS=https://ticketrouter-frontend-saj6.onrender.com` on `ticketrouter-api` and redeployed. Verified browser ticket submission (`TKT-000001`), Manager Dashboard, All Tickets page reload persistence, Swagger `GET /api/tickets`, and Colab [TicketRouter_Part6.ipynb](../../notebooks/06_Deployment/TicketRouter_Part6.ipynb) verification (`TKT-000002`, `/api/reports/*`, `CORS` HTTP `200`).

---

## Part 7 — Evidently AI Monitoring & Scheduled GitHub Actions (Steps 30–34)

1. **Step 30–32 Setup & Workflow Config (`0f4ca52`)**: Inspected `requirements-monitor.txt`, `reference_monitoring.csv`, `src/monitor.py`, and `.github/workflows/monitor.yml`; added `TICKETROUTER_API_URL: https://ticketrouter-api-i13s.onrender.com/api/tickets` to `.github/workflows/monitor.yml` and pushed `TicketRouter_Part7.ipynb` to `origin/main` (`0f4ca52`).
2. **Step 33 Root-Cause Diagnosis & Fix (`baa3cca`)**: Initial monitoring execution in Colab and GitHub Actions Run `51354551564` failed with `ValueError: The number of classes has to be greater than one; got 1 class` inside Evidently `0.7.23`'s `roc_auc_domain_classifier` because `queue` labels were auto-inferred as free-form `Text`. Added explicit `DataDefinition(numerical_columns=["text_length", "word_count"], categorical_columns=["queue"])` + `Dataset.from_pandas(...)` in [src/monitor.py](../../src/monitor.py) and pushed `baa3cca`.
3. **Step 34 GitHub Actions Verification (`51355672312`)**: Triggered `TicketRouter Evidently Monitoring` (`workflow_dispatch` on `main`), achieving `Success` in `57s` (`17,026` reference vs `2` current tickets, `3/3` drifted via Wasserstein & Jensen-Shannon distances, `DRIFT DETECTED`). Downloaded `ticketrouter-evidently-2` (`1.12 MB`, SHA-256 `25F74F1A...`), extracted `monitoring_status_20261223_142647.json` & `drift_report_20261223_142647.html` into gitignored `reports/`, and inspected the rendered Evidently HTML visualizations in browser (`0` console errors).
4. **Google Colab Full Execution (`TicketRouter_Part7.ipynb`)**: Executed all 7 cells (`[13]`–`[19]` covering Steps 30–34) against `baa3cca`, verifying `Evidently 0.7.23`, `Pandas 2.2.3`, `reference_monitoring.csv` (`17,026` rows, `0` nulls), Render `/health` `200`, `monitoring_status_20261223_143201.json` + `drift_report_20261223_143201.html`, and Run `51355672312`, then saved the executed `34,613`-byte notebook locally.
