# TicketRouter — Part 5: GitHub Actions CI/CD Guide (Steps 24–26)

## 1. Objective

Inspect and verify the GitHub Actions CI/CD pipeline in [.github/workflows/ci.yml](../../.github/workflows/ci.yml), confirm backend and frontend validation pass cleanly on GitHub-hosted Ubuntu runners, verify Docker job dependencies, and document the missing `model-v1.0.0` release as the pending blocker for Part 6 Docker/hosted deployment.

---

## 2. Step 24 — Workflow Inspection (`.github/workflows/ci.yml`)

### Triggers, Permissions & Concurrency
- **Triggers**: `push` and `pull_request` targeting branch `main`.
- **Permissions**: `contents: read` (checkout & release download), `packages: write` (GHCR push).
- **Concurrency**: `ticketrouter-ci-${{ github.ref }}` with `cancel-in-progress: true`.

### Jobs & Dependencies
1. **`backend-ci` (`Backend validation`, `ubuntu-latest`)**:
   - Python `3.11` (`actions/setup-python@v5`, pip cache keyed on `requirements-serve.txt`).
   - Installs `requirements-serve.txt`, CPU-only `torch` (`https://download.pytorch.org/whl/cpu`), `"pytest>=8.0"`, and `"httpx>=0.27"`.
   - Runs `python -m compileall -q app src`, `python -m pytest -v` (all 11 tests), and verifies `from app.main import app; assert app.title == "TicketRouter API"`.
2. **`frontend-ci` (`Frontend validation`, `ubuntu-latest`, working dir `frontend`)**:
   - Node `22` (`actions/setup-node@v4`, npm cache keyed on `frontend/package-lock.json`).
   - Runs `npm ci`, `npm run lint`, and `npm run build`.
3. **`docker-build-push` (`Build and publish Docker image`, `ubuntu-latest`)**:
   - `needs: [backend-ci, frontend-ci]` — executes **only** after both validation jobs succeed.
   - `if: github.event_name == 'push' && github.ref == 'refs/heads/main'` — never publishes from untrusted pull requests.
   - Downloads `ticketrouter-model-v1.zip` from release `model-v1.0.0`, unzips into `models/`, verifies `config.json`, `model.pt`, `featurizer.json`, logs into `ghcr.io` with `GITHUB_TOKEN`, normalizes `ghcr.io/${GITHUB_REPOSITORY,,}` to lowercase (`d71de02`), and builds/pushes `:latest` and `:${{ github.sha }}`.

---

## 3. Step 25 & Step 26 — Verification Summary & Pending Part 6 Blocker

- **Verified Green Validation**: Both `Backend validation` (`40s`) and `Frontend validation` (`15s`) completed with **`success`** in Run `51303711297` (`d71de02`).
- **Pending Docker Publishing Blocker (Deferred to Part 6)**: `Build and publish Docker image` executed only after both validation jobs succeeded and failed at `Download production model release` because GitHub Release `model-v1.0.0` (`ticketrouter-model-v1.zip`) is intentionally deferred until Part 6.

---

## 4. Simple Viva Explanations

- **Why does `docker-build-push` use `needs: [backend-ci, frontend-ci]`?** So a broken backend test or broken frontend build blocks container publishing automatically.
- **Why restrict publishing with `if: github.event_name == 'push' && github.ref == 'refs/heads/main'`?** Pull requests from forks should trigger validation checks without receiving registry push access or publishing unmerged code as `latest`.
- **Why normalize `${GITHUB_REPOSITORY,,}`?** OCI/Docker registry repository names must be strictly lowercase (`ysirishchandra-lgtm/ticketrouter`), whereas our GitHub repo name contains uppercase letters (`TicketRouter`).
