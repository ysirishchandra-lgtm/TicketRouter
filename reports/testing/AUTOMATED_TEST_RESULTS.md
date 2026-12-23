# TicketRouter — Automated Test Results (Part 4)

**Environment**: Google Colab Free Python 3 CPU Runtime (`Linux`, `Python 3.13.18`, `pytest 9.2.0`, `httpx 0.29.0`, `fastapi 0.168.1`, `torch 2.14.1+cpu`)  
**Repository Commit Tested**: `353e09b2ee1be9b4fa9d7b6346a990436af486ee`

---

## 1. Initial Run Before Fixture Isolation Fix (Baseline Failure Evidence)

Executed against `93033e8` in a clean workspace (`models/` absent):
- **Command**: `python -m pytest -v`
- **Result**: `5 passed, 6 errors in 4.23s`
- **Passed**: All 5 unit tests in `tests/test_features_model.py`.
- **Errored at setup**: All 6 tests in `tests/test_api.py` failed at `tests/test_api.py:31` -> `app/main.py:20` -> `app/predictor.py:17` with `FileNotFoundError: [Errno 2] No such file or directory: '/content/ticketrouter/models/config.json'`.

---

## 2. Final Verified Runs After `353e09b` Fix

### Step 19 — Unit Tests (`python -m pytest tests/test_features_model.py -v`)
- **Collected**: 5 | **Passed**: 5 | **Failed**: 0 | **Skipped**: 0 | **Duration**: `1.94s` | **Exit Code**: `0`
- `tests/test_features_model.py::test_tokenize` — `PASSED`
- `tests/test_features_model.py::test_stable_hash` — `PASSED`
- `tests/test_features_model.py::test_bigrams` — `PASSED`
- `tests/test_features_model.py::test_unknown_words` — `PASSED`
- `tests/test_features_model.py::test_model_output_shape` — `PASSED`

### Step 20 — API Integration Tests (`python -m pytest tests/test_api.py -v`)
- **Collected**: 6 | **Passed**: 6 | **Failed**: 0 | **Skipped**: 0 | **Duration**: `4.00s` | **Exit Code**: `0`
- `tests/test_api.py::test_health_endpoint` — `PASSED`
- `tests/test_api.py::test_create_ticket` — `PASSED`
- `tests/test_api.py::test_get_ticket` — `PASSED`
- `tests/test_api.py::test_list_tickets` — `PASSED`
- `tests/test_api.py::test_invalid_priority` — `PASSED`
- `tests/test_api.py::test_missing_ticket` — `PASSED`

### Step 21 — Complete Test Suite (`python -m pytest -v`)
- **Collected**: 11 | **Passed**: 11 | **Failed**: 0 | **Skipped**: 0 | **Warnings**: 0 | **Duration**: `3.03s` | **Exit Code**: `0`

### Step 23 — Explicit Dependency Install + Bytecode Compile + Suite Rerun
- `python -m pip install "pytest>=8.0" "httpx>=0.27"` -> `pytest 9.2.0`, `httpx 0.29.0` satisfied
- `python -m compileall -q app src` -> Exit code `0`
- `python -m pytest -v` -> **11 passed in 2.86s** (Exit code `0`, `0` warnings)

---

## 3. GitHub Actions CI Verification (Automatic Push Trigger — No Part 5 Work Started)

| Commit | Workflow Run ID | `Backend validation` | `Frontend validation` | `Build and publish Docker image` |
| :--- | :--- | :--- | :--- | :--- |
| `93033e8` (before fix) | `51299525119` | `failure` | `success` | `skipped` |
| `353e09b` (after fix) | `51300329004` | **`success`** | **`success`** | `failure` *(expected until Part 5/6 release `model-v1.0.0` exists)* |

---

## 4. Execution Evidence

- Executed Colab Notebook: [TicketRouter_Part4.ipynb](file:///C:/Users/User/Desktop/TicketRouter/TicketRouter_Part4.ipynb)
- Captured Colab Screenshot: `C:/Users/User/.gemini/antigravity/brain/e2f5e4cb-f965-4bb2-86b0-06783280fd70/browser_evidence/74e070ac-d163-4286-9488-ea5a520502cc/final_step_30.png`
