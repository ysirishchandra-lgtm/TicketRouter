# TicketRouter — Troubleshooting Log (Parts 1 to 7)

## 1. `TestClient(app)` Fixture Setup Fails with `FileNotFoundError: models/config.json` (Part 4, Steps 20–22)

- **Symptom**: Running `python -m pytest -v` in a fresh Colab runtime or GitHub Actions `backend-ci` failed with `5 passed, 6 errors in 4.23s`:
  - `tests/test_api.py:31` (`with TestClient(app) as test_client:`) -> `app/main.py:20` (`lifespan`) -> `app/predictor.py:17`: `FileNotFoundError: [Errno 2] No such file or directory: '/content/ticketrouter/models/config.json'`.
- **Root Cause**: `/models` is gitignored so clean checkouts do not have trained model binaries on disk. Entering `with TestClient(app) as test_client:` executes FastAPI's `lifespan` startup (which instantiates `TicketPredictor()`) *before* `app.state.predictor = MockPredictor()` runs inside the `with` block.
- **Solution (`353e09b`)**: Added `monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)` right before `with TestClient(app) as test_client:` in [tests/test_api.py](../../tests/test_api.py), keeping post-startup `app.state.predictor = MockPredictor()` and leaving `app/main.py` and `app/predictor.py` unmodified.
- **Verification**: Both Colab (`11 passed in 3.03s`, rerun `11 passed in 2.86s`) and GitHub Actions `Backend validation` (`Run 51300329004`) passed.

---

## 2. GitHub Actions `docker-build-push` Fails on `main` Pushes (Parts 1–4)

- **Symptom**: `Build and publish Docker image` fails on `push` to `main` in [ci.yml](../../.github/workflows/ci.yml), while `Backend validation` and `Frontend validation` pass.
- **Root Cause**: The `docker-build-push` job runs `gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`, which does not exist on the student repository until Part 5/6 release packaging.
- **Resolution**: Expected behavior prior to Part 5/6; do not bypass or fabricate a release before Part 5/6.

---

## 3. Colab Frontend Preview Calling Wrong `localhost:8000` (Part 3, Step 17)

- **Symptom**: Opening a Colab Vite preview URL (`*.colab.googleusercontent.com` / `*.r.colab.dev`) with `VITE_API_BASE_URL=http://127.0.0.1:8000` causes the user's browser to target the laptop's localhost instead of Colab's backend.
- **Solution (`192d1db`)**: Added dev-server `server.proxy` (`/api`, `/health`, `/docs`, `/openapi.json` → `http://127.0.0.1:8000`) in [frontend/vite.config.js](../../frontend/vite.config.js) and used empty `VITE_API_BASE_URL=` in Colab `.env.local` while preserving `import.meta.env.VITE_API_BASE_URL` for local runs.

---

## 4. Colab Free-Tier "Too Many Sessions" & PowerShell `npm.ps1` Policy

- **Colab Runtime Limit**: Opening a second Colab notebook while an earlier runtime is still connected triggers *"Too many sessions"*. Terminate unused sessions via **Manage sessions** before connecting; Part 1/Part 2 models remain persisted in Drive (`/content/drive/MyDrive/ticketrouter-dvc`).
- **Windows PowerShell**: Running `npm` directly hits `npm.ps1` execution policy restrictions; use `npm.cmd` when checking npm locally on Windows.

---

## 5. Mixed-Case GitHub Repository Name vs Lowercase GHCR Image Tags (Part 5, Step 24)

- **Issue**: [.github/workflows/ci.yml](../../.github/workflows/ci.yml) originally tagged images as `ghcr.io/${{ github.repository }}:latest`. For `ysirishchandra-lgtm/TicketRouter`, uppercase letters violate OCI/Docker lowercase repository naming rules.
- **Solution (`d71de02`)**: Added a `Normalize GHCR image repository name` step (`echo "image=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_OUTPUT"`) so Docker tags resolve cleanly to `ghcr.io/ysirishchandra-lgtm/ticketrouter:latest` and `:${{ github.sha }}` when release `model-v1.0.0` is published in Part 6.

---

## 6. Pending Docker Publishing Blocker in Part 5 (`Download production model release`)

- **Symptom**: In Run `51303711297`, `Backend validation` and `Frontend validation` both succeeded, while `Build and publish Docker image` failed on `gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`.
- **Root Cause & Status**: Per strict Lab Manual progression, Part 5 verifies CI validation (`Steps 24–26`), while publishing `model-v1.0.0` and container/hosted deployment belong to **Part 6**. Recorded as an expected pending blocker for Part 6.

---

## 7. `pip install torch` `ReadTimeoutError` During Local `docker build` (Part 6, Step 27.3)

- **Symptom**: First `docker build -t ticketrouter-api:v1.0.0 .` timed out at layer `[5/8]` (`ReadTimeoutError` on `download-r2.pytorch.org` partway through `torch-2.16.0+cpu` 223 MB wheel).
- **Resolution**: Retried `docker build -t ticketrouter-api:v1.0.0 .`, reusing cached layers `[1/8]`–`[4/8]`; `[5/8]`–`[8/8]` completed cleanly (`exit code 0`).

---

## 8. Private GHCR Image Blocked on Render Free Tier (`No public image found`) (Part 6, Step 28)

- **Symptom**: After pushing `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`, anonymous GHCR pull returned `(401) Unauthorized` and Render **Existing Image** (`No credential`) disabled **Connect** with *"No public image found. It looks like you may be using a private image..."*.
- **Root Cause**: Newly pushed personal GHCR packages default to **Private**.
- **Resolution**: Changed package visibility on GitHub Packages to **Public** (educational non-commercial use under `CC-BY-NC-4.0`) and verified anonymous `HTTP 200` pull; also explicitly switched Render Compute from the `$7 / month` default radio button to **`Free` (`$0 / month`)**.

---

## 9. Ephemeral SQLite Storage & Cross-Origin Subframe Limits (Part 6, Step 29)

- **SQLite Persistence**: `ticketrouter.db` persists across browser refreshes while `ticketrouter-api` stays running (`TKT-000001` & `TKT-000002` verified), but resets whenever a Free Render instance spins down, restarts, or redeploys.
- **CORS Setup**: Added `TICKETROUTER_CORS_ORIGINS=https://ticketrouter-frontend-saj6.onrender.com` (no trailing slash) on `ticketrouter-api` (`app/main.py` reads comma-separated origins).
- **CI vs Local Docker Desktop**: Because `model-v1.0.0` GitHub Release was deferred/not uploaded, automated GitHub Actions `Build and publish Docker image` (`51349380518`) remains `failure` even though Docker Desktop built and published `:v1.0.0` / `:latest` cleanly to GHCR.

---

## 10. Evidently `0.7.23` `ValueError: got 1 class` in `src/monitor.py` (Part 7, Steps 33–34)

- **Symptom**: Running `python -m src.monitor` against 2 live tickets in Colab and GitHub Actions Run #1 (`51354551564`) crashed inside `evidently/legacy/utils/data_drift_utils.py` (`roc_auc_domain_classifier`) with `ValueError: The number of classes has to be greater than one; got 1 class`.
- **Root Cause**: Passing raw pandas DataFrames to `Report([DataDriftPreset()]).run(...)` without an explicit `DataDefinition` caused Evidently `0.7.23` to infer multi-word string labels in `queue` (e.g., `"Billing and Payments"`) as `Text` rather than `Categorical`. With `17,026` reference vs `2` current rows, the internal text domain classifier split ended up with a single class in `y_train`.
- **Solution (`baa3cca`)**: Wrapped both DataFrames with `DataDefinition(numerical_columns=["text_length", "word_count"], categorical_columns=["queue"])` and `Dataset.from_pandas(...)` in [src/monitor.py](../../src/monitor.py). Numerical features now evaluate cleanly with normed Wasserstein distance and `queue` evaluates with Jensen-Shannon distance.
- **Note on `TICKETROUTER_API_URL` & Spin-Down**: `src/monitor.py` calls `requests.get(API_URL)` directly, so `TICKETROUTER_API_URL` in [.github/workflows/monitor.yml](../../.github/workflows/monitor.yml) must include `/api/tickets`. If Render's free backend spins down and clears SQLite before a scheduled `cron: "30 2 * * *"` check, `/api/tickets` returns empty and `src/monitor.py` exits cleanly with `RuntimeError("No production tickets available.")` until new tickets exist.
