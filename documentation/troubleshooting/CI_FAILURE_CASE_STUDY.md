# TicketRouter — CI & Operations Failure Case Study

Documenting genuine failures encountered across automated testing, CI/CD, containerization, and AI monitoring, together with root causes, fixes, and verification status.

---

## Case Study 1 (RESOLVED) — API Integration Test Setup Fails in Clean CI & Colab Environments

- **Affected Component**: [tests/test_api.py](../../tests/test_api.py) (`client` fixture)
- **Where Observed**: Colab initial Part 4 run (`93033e8`) and GitHub Actions Run `51299525119` (`Backend validation` failed).
- **Original Error**:
  - `pytest -v` returned `5 passed, 6 errors in 4.23s` (all 6 API tests in `tests/test_api.py` errored at fixture setup).
  - Exact traceback chain: `tests/test_api.py:31` (`with TestClient(app) as test_client:`) -> `app/main.py:20` (`lifespan`) -> `app/predictor.py:17`: `FileNotFoundError: [Errno 2] No such file or directory: '.../models/config.json'`.
- **Root Cause**: `/models` is intentionally gitignored so model weights are never committed to Git. Entering `with TestClient(app) as test_client:` triggers FastAPI's `lifespan` context manager *before* any code inside the `with` block executes. Because `lifespan` instantiates `TicketPredictor()`, test startup crashed whenever `models/` was absent (even though `app.state.predictor = MockPredictor()` was assigned inside the `with` block).
- **Correction Implemented (`353e09b`)**:
  ```python
  # Isolate FastAPI lifespan startup from requiring trained model files on disk
  monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)

  with TestClient(app) as test_client:
      # Override the real predictor after FastAPI lifespan startup
      app.state.predictor = MockPredictor()
      yield test_client
  ```
- **Why the Correction Works**: Patching `app.main.TicketPredictor` before entering `TestClient(app)` lets `lifespan` execute cleanly without disk model binaries while still initializing the temporary `TICKETROUTER_DB` schema via `init_db()`, then retains the post-startup `MockPredictor` override and automatic `monkeypatch` teardown. Neither `app/main.py`, `app/predictor.py`, nor test assertions were modified.
- **Verification Evidence**:
  - Colab Part 4 & Part 8 (`TicketRouter_Part8.ipynb`, `models/ exists before tests: False`): **`11 passed in 2.38s`** (`0` errors, `0` warnings).
  - GitHub Actions `Backend validation`: consistently **`success`** across commits `353e09b`, `4185119`, `d71de02`, `9696ac1`, and `1a16a55` (Run `51363747528`).

---

## Case Study 2 (RESOLVED) — Uppercase GHCR Image Naming Error in CI

- **Affected Component**: [.github/workflows/ci.yml](../../.github/workflows/ci.yml) (`docker-build-push` job)
- **Root Cause**: Tagging `ghcr.io/${{ github.repository }}` resolves to `ghcr.io/ysirishchandra-lgtm/TicketRouter`, violating OCI/Docker strict lowercase repository naming rules.
- **Correction Implemented (`d71de02`)**: Added step `Normalize GHCR image repository name` (`echo "image=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_OUTPUT"`), producing `ghcr.io/ysirishchandra-lgtm/ticketrouter`.

---

## Case Study 3 (RESOLVED) — Evidently `0.7.23` Text-Classifier Crash on Monitoring Queue Column

- **Affected Component**: [src/monitor.py](../../src/monitor.py) and [.github/workflows/monitor.yml](../../.github/workflows/monitor.yml)
- **Where Observed**: Colab initial Part 7 run and GitHub Actions Monitoring Run #1 (`51354551564`, `0f4ca52`).
- **Original Error**: `ValueError: The number of classes has to be greater than one; got 1 class` inside `evidently/legacy/utils/data_drift_utils.py` (`roc_auc_domain_classifier`).
- **Root Cause**: Without an explicit schema, Evidently `0.7.23` inferred multi-word `queue` labels (e.g., `"Billing and Payments"`) as free-form `Text` rather than `Categorical`. With `17,026` reference vs `2` current tickets, the internal text domain classifier received only one class in a training split.
- **Correction Implemented (`baa3cca`)**: Wrapped both DataFrames in `DataDefinition(numerical_columns=["text_length", "word_count"], categorical_columns=["queue"])` and `Dataset.from_pandas(...)`, switching `queue` evaluation cleanly to Jensen-Shannon distance.
- **Verification Evidence**: GitHub Actions `TicketRouter Evidently Monitoring` Run #2 (`51355672312`) completed **`success`** in `57s` (`artifact: ticketrouter-evidently-2`).

---

## Case Study 4 (RESOLVED) — Local Docker Build Timeout & Private GHCR Render Error

1. **CPU PyTorch Wheel `ReadTimeoutError`**: Initial `docker build -t ticketrouter-api:v1.0.0 .` timed out mid-download (`download-r2.pytorch.org`, 223 MB wheel); retrying immediately reused cached layers `[1/8]`–`[4/8]` and completed `ticketrouter-api:v1.0.0` (`18d666a160a2`).
2. **Private GHCR Image Accessibility Error (`401 Unauthorized` / `No public image found`)**: Newly pushed GHCR packages default to `Private`, blocking Render's unauthenticated Free `Existing Image` pull. Changing `ghcr.io/ysirishchandra-lgtm/ticketrouter` visibility to **Public** (educational non-commercial use under `CC-BY-NC-4.0`) resolved anonymous HTTP `200` pull and enabled Render Free deployment.

---

## Case Study 5 (BLOCKER RESOLVED IN FINAL COMPLETION) — Missing `model-v1.0.0` Release Asset in Docker CI

- **Original Error**: Across runs `51300329004` through `51363747528`, `Backend validation` and `Frontend validation` succeeded while `Build and publish Docker image` failed at `Download production model release` (`gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`) because no GitHub release existed on `origin`.
- **Resolution**: Created GitHub Release `model-v1.0.0` (`TicketRouter Model v1.0.0`) on `origin` with `CC-BY-NC-4.0` attribution and attached `ticketrouter-model-v1.zip` (`37,842,028` bytes, SHA-256 `3189deb0...`), then re-triggered `TicketRouter CI` to verify automated GHCR publishing.
