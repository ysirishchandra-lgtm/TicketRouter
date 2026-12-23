# TicketRouter — Part 4: Automated Testing Guide (Steps 19–23)

## 1. Objective

Verify the unit behavior of text featurization and the PyTorch `FastText` architecture, verify the FastAPI endpoints with isolated SQLite + mocked inference, diagnose any test-environment startup coupling, and confirm CI dependency parity (`pytest>=8.0`, `httpx>=0.27`).

---

## 2. Files Inspected & Architecture Summary

- **[tests/test_features_model.py](file:///C:/Users/User/Desktop/TicketRouter/tests/test_features_model.py)**: 5 pure unit tests covering [src/features.py](file:///C:/Users/User/Desktop/TicketRouter/src/features.py) and [src/model.py](file:///C:/Users/User/Desktop/TicketRouter/src/model.py).
- **[tests/test_api.py](file:///C:/Users/User/Desktop/TicketRouter/tests/test_api.py)**: 6 FastAPI integration tests using Starlette `TestClient(app)`, pytest `tmp_path` (`TICKETROUTER_DB`), `monkeypatch`, and `MockPredictor`.
- **[app/main.py](file:///C:/Users/User/Desktop/TicketRouter/app/main.py)** & **[app/predictor.py](file:///C:/Users/User/Desktop/TicketRouter/app/predictor.py)**: `lifespan` calls `init_db()` and `TicketPredictor()`, which loads `models/config.json`, `models/featurizer.json`, and `models/model.pt`.
- **[app/database.py](file:///C:/Users/User/Desktop/TicketRouter/app/database.py)**: Reads `TICKETROUTER_DB` per connection (falling back to project root `ticketrouter.db`).
- **[pyproject.toml](file:///C:/Users/User/Desktop/TicketRouter/pyproject.toml)**: Sets `pythonpath = ["."]` and `testpaths = ["tests"]`.
- **[.github/workflows/ci.yml](file:///C:/Users/User/Desktop/TicketRouter/.github/workflows/ci.yml)**: `backend-ci` installs `requirements-serve.txt`, CPU `torch`, `"pytest>=8.0"`, and `"httpx>=0.27"`, compiles `app` & `src`, runs `pytest -v`, and verifies `app.title == "TicketRouter API"`.

---

## 3. Step 22 — Understanding the `TestClient` Lifespan & Isolation Pattern

In FastAPI, entering `with TestClient(app) as test_client:` triggers the `@asynccontextmanager` `lifespan(app)`:
1. `init_db()` creates the SQLite schema at `os.getenv("TICKETROUTER_DB", ...)`. Because `monkeypatch.setenv("TICKETROUTER_DB", str(db_path))` runs before `init_db()` and before `TestClient(app)`, tests never touch production `ticketrouter.db`.
2. `app.state.predictor = TicketPredictor()` executes inside `lifespan`. Assigning `app.state.predictor = MockPredictor()` **before** `with TestClient(app)` gets overwritten during startup, whereas assigning it **inside** the `with` block overrides it after startup.
3. **Critical Clean-Checkout Caveat (Fixed in `353e09b`)**: Because `/models` is excluded via `.gitignore`, clean CI runners (`backend-ci`) and clean Colab sessions lack `models/config.json`. Patching `monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)` inside the `client` fixture keeps `lifespan` executing normally without requiring 81 MB of DVC model files on disk, while still preserving `app.state.predictor = MockPredictor()` post-startup and leaving `app/main.py` untouched.

---

## 4. Simple Viva Explanations

- **Unit test vs Integration test**: Unit tests (`test_features_model.py`) verify isolated functions (`tokenize`, `stable_hash`, `Featurizer`, `FastText` tensor shapes) with zero external services. Integration tests (`test_api.py`) test FastAPI routing, Pydantic validation, status codes, and SQLite persistence together using `TestClient`.
- **Why use `MockPredictor` in API tests instead of the real 40 MB model?**: Mock-based API tests keep CI fast and deterministic without downloading DVC artifacts, verifying API contracts (`201`, `400`, `404`, DB writes), while real model inference and `0.60` confidence routing were separately verified end-to-end in Part 2.
- **Why install `httpx` explicitly in CI (`Step 23`)?**: Starlette's `TestClient` uses `httpx` internally. Colab pre-installs `httpx`, so forgetting it in `ci.yml` causes `RuntimeError: The starlette.testclient module requires the httpx package to be installed` on clean Ubuntu runners.
