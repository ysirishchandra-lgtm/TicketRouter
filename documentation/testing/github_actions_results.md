# TicketRouter — GitHub Actions CI/CD Results (Part 5)

**Repository**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Workflow**: `TicketRouter CI` ([.github/workflows/ci.yml](../../.github/workflows/ci.yml))

---

## 1. Chronological CI Run Comparison

| Commit SHA | Run ID | Run URL | `Backend validation` | `Frontend validation` | `Build and publish Docker image` | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `93033e8` | `51299525119` | `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51299525119` | `failure` | `success` | `skipped` | Pre-fix run: `tests/test_api.py` failed during `TestClient(app)` lifespan (`FileNotFoundError: models/config.json`). |
| `353e09b` | `51300329004` | `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51300329004` | **`success`** | **`success`** | `failure` | Part 4 fixture isolation fix made all 11 backend tests pass on CI. |
| `4185119` | `51302423787` | `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51302423787` | **`success`** (`39s`) | **`success`** (`11s`) | `failure` (`10s`) | Part 4 docs sync; validation jobs green. |
| `d71de02` | `51303711297` | `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51303711297` | **`success`** (`40s`) | **`success`** (`15s`) | `failure` (`5s`) | Added lowercase GHCR image normalization + `TicketRouter_Part5.ipynb`; Docker job blocked only on `Download production model release` (deferred to Part 6). |

---

## 2. Detailed Job & Step Breakdown — Verified Run `51303711297` (`d71de02`)

### Job 1: `Backend validation` (`id: 158484979420`) — **`success`**
- **URL**: `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51303711297/job/158484979420`
- **Duration**: `09:58:26Z` → `09:59:06Z` (`40s`)
- **Steps**: Checkout (`success`), Setup Python `3.11` (`success`), Install dependencies (`success`), Compile backend and model code (`success`), Run backend unit tests — all 11 tests (`success`), Verify backend imports (`success`).

### Job 2: `Frontend validation` (`id: 158484980039`) — **`success`**
- **URL**: `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51303711297/job/158484980039`
- **Duration**: `09:58:27Z` → `09:58:42Z` (`15s`)
- **Steps**: Checkout (`success`), Setup Node `22` (`success`), Install dependencies `npm ci` (`success`), Lint frontend (`success`), Build frontend (`success`).

### Job 3: `Build and publish Docker image` (`id: 158485466204`) — **`failure` (Pending Part 6 Release)**
- **URL**: `https://github.com/ysirishchandra-lgtm/TicketRouter/actions/runs/51303711297/job/158485466204`
- **Duration**: `09:59:12Z` → `09:59:17Z` (`5s`, started only after both validation jobs completed at `09:59:06Z`)
- **Steps**:
  - `Checkout repository`: `success`
  - `Download production model release`: `failure` (`model-v1.0.0` release is intentionally not published yet; deferred to Part 6)
  - `Extract production model`, `Set up Docker Buildx`, `Log in to GitHub Container Registry`, `Normalize GHCR image repository name`, `Build and push Docker image`: `skipped`

---

## 3. Evidence Screenshots

- Part 4 Colab passing test suite: [part4_colab_tests.png](../../screenshots/ci_cd/part4_colab_tests.png)
- Part 5 Releases page showing missing `model-v1.0.0` release (pending Part 6 blocker): [part5_github_releases_pending.png](../../screenshots/ci_cd/part5_github_releases_pending.png)
