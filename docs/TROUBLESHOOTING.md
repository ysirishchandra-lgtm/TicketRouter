# TicketRouter — Troubleshooting Log (Parts 1 to 4)

## 1. `TestClient(app)` Fixture Setup Fails with `FileNotFoundError: models/config.json` (Part 4, Steps 20–22)

- **Symptom**: Running `python -m pytest -v` in a fresh Colab runtime or GitHub Actions `backend-ci` failed with `5 passed, 6 errors in 4.23s`:
  - `tests/test_api.py:31` (`with TestClient(app) as test_client:`) -> `app/main.py:20` (`lifespan`) -> `app/predictor.py:17`: `FileNotFoundError: [Errno 2] No such file or directory: '/content/ticketrouter/models/config.json'`.
- **Root Cause**: `/models` is gitignored so clean checkouts do not have trained model binaries on disk. Entering `with TestClient(app) as test_client:` executes FastAPI's `lifespan` startup (which instantiates `TicketPredictor()`) *before* `app.state.predictor = MockPredictor()` runs inside the `with` block.
- **Solution (`353e09b`)**: Added `monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)` right before `with TestClient(app) as test_client:` in [tests/test_api.py](../tests/test_api.py), keeping post-startup `app.state.predictor = MockPredictor()` and leaving `app/main.py` and `app/predictor.py` unmodified.
- **Verification**: Both Colab (`11 passed in 3.03s`, rerun `11 passed in 2.86s`) and GitHub Actions `Backend validation` (`Run 51300329004`) passed.

---

## 2. GitHub Actions `docker-build-push` Fails on `main` Pushes (Parts 1–4)

- **Symptom**: `Build and publish Docker image` fails on `push` to `main` in [ci.yml](../.github/workflows/ci.yml), while `Backend validation` and `Frontend validation` pass.
- **Root Cause**: The `docker-build-push` job runs `gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`, which does not exist on the student repository until Part 5/6 release packaging.
- **Resolution**: Expected behavior prior to Part 5/6; do not bypass or fabricate a release before Part 5/6.

---

## 3. Colab Frontend Preview Calling Wrong `localhost:8000` (Part 3, Step 17)

- **Symptom**: Opening a Colab Vite preview URL (`*.colab.googleusercontent.com` / `*.r.colab.dev`) with `VITE_API_BASE_URL=http://127.0.0.1:8000` causes the user's browser to target the laptop's localhost instead of Colab's backend.
- **Solution (`192d1db`)**: Added dev-server `server.proxy` (`/api`, `/health`, `/docs`, `/openapi.json` → `http://127.0.0.1:8000`) in [frontend/vite.config.js](../frontend/vite.config.js) and used empty `VITE_API_BASE_URL=` in Colab `.env.local` while preserving `import.meta.env.VITE_API_BASE_URL` for local runs.

---

## 4. Colab Free-Tier "Too Many Sessions" & PowerShell `npm.ps1` Policy

- **Colab Runtime Limit**: Opening a second Colab notebook while an earlier runtime is still connected triggers *"Too many sessions"*. Terminate unused sessions via **Manage sessions** before connecting; Part 1/Part 2 models remain persisted in Drive (`/content/drive/MyDrive/ticketrouter-dvc`).
- **Windows PowerShell**: Running `npm` directly hits `npm.ps1` execution policy restrictions; use `npm.cmd` when checking npm locally on Windows.

---

## 5. Mixed-Case GitHub Repository Name vs Lowercase GHCR Image Tags (Part 5, Step 24)

- **Issue**: [.github/workflows/ci.yml](../.github/workflows/ci.yml) originally tagged images as `ghcr.io/${{ github.repository }}:latest`. For `ysirishchandra-lgtm/TicketRouter`, uppercase letters violate OCI/Docker lowercase repository naming rules.
- **Solution (`d71de02`)**: Added a `Normalize GHCR image repository name` step (`echo "image=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_OUTPUT"`) so Docker tags resolve cleanly to `ghcr.io/ysirishchandra-lgtm/ticketrouter:latest` and `:${{ github.sha }}` when release `model-v1.0.0` is published in Part 6.

---

## 6. Pending Docker Publishing Blocker in Part 5 (`Download production model release`)

- **Symptom**: In Run `51303711297`, `Backend validation` and `Frontend validation` both succeeded, while `Build and publish Docker image` failed on `gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`.
- **Root Cause & Status**: Per strict Lab Manual progression, Part 5 verifies CI validation (`Steps 24–26`), while publishing `model-v1.0.0` and container/hosted deployment belong to **Part 6**. Recorded as an expected pending blocker for Part 6.
