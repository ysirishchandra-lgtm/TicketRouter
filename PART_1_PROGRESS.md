# TicketRouter — Part 1 Progress Tracker

Last Updated: 2026-12-23
Repository (`origin`): https://github.com/ysirishchandra-lgtm/TicketRouter
Upstream Reference (`upstream`): https://github.com/scott2srikanth1/ticketrouter (push disabled)
Branch: `main`

---

## Phase A — Local Workspace & GitHub Synchronization (Antigravity)

| ID | Task | Status | Verified Evidence / Output |
| :--- | :--- | :--- | :--- |
| A1 | Inspect local workspace & Git configuration | `[x] VERIFIED` | `C:\Users\User\Desktop\TicketRouter` was empty; `git 2.56.1.windows.2`, user `ysirishchandra-lgtm`, `credential.helper=manager`. |
| A2 | Inspect destination & upstream repositories | `[x] VERIFIED` | `git ls-remote` confirmed `origin` empty (0 refs) and `upstream/main` at `3611628bc1ecdb41c980941c1015015a6ef9b8a7`. |
| A3 | Clone original TicketRouter repo preserving history | `[x] VERIFIED` | Cloned directly into workspace root via `git clone --origin upstream ... .`; commit history & tag `model-v1.0.0` preserved. |
| A4 | Configure `origin` and `upstream` remotes safely | `[x] VERIFIED` | `origin` -> `ysirishchandra-lgtm/TicketRouter.git`; `upstream` -> `scott2srikanth1/ticketrouter.git` (`pushurl=no_push`). |
| A5 | Verify GitHub authentication & push permissions | `[x] VERIFIED` | `git push --dry-run origin main` succeeded (`* [new branch] main -> main`). |
| A6 | Push preserved source code without force-push | `[x] VERIFIED` | `git push -u origin main` succeeded; `git ls-remote origin` confirmed `3611628bc1ecdb41c980941c1015015a6ef9b8a7` on `refs/heads/main`. |
| A7 | Inspect pipeline, dependencies, DVC, MLflow, Colab files | `[x] VERIFIED` | Inspected `requirements*.txt`, `params.yaml`, `dvc.yaml`, `dvc.lock`, `.dvc/config`, `src/*.py`, `TicketRouter_Recovery.ipynb`, `app/predictor.py`, `.github/workflows/ci.yml`. |
| A8 | Create workflow docs, progress tracker & handover | `[x] VERIFIED` | Created `docs/ANTIGRAVITY_COLAB_WORKFLOW.md`, `PART_1_PROGRESS.md`, `SESSION_HANDOVER.md`. |

---

## Phase B — Lab Manual Part 1 Execution (Google Colab — Steps 1 to 12)

> **Status Summary**: `0 / 12` Colab execution steps completed. Do NOT mark any step completed until actually executed and verified in Google Colab.

| Step | Lab Manual Step | Status | Verification Criteria | Recorded Results / Notes |
| :--- | :--- | :--- | :--- | :--- |
| Step 1 | Open Google Colab and clone `origin` into `/content/ticketrouter` | `[ ] PENDING` | `git status --short --branch` shows `## main...origin/main` | _Not yet executed_ |
| Step 2 | Mount Google Drive for DVC and MLflow persistence | `[ ] PENDING` | `/content/drive/MyDrive/ticketrouter-dvc` and `ticketrouter-mlflow/artifacts` exist | _Not yet executed_ |
| Step 3 | Install project dependencies (`requirements.txt`) | `[ ] PENDING` | Clean pip install + runtime restart if pre-loaded libraries upgraded | _Not yet executed_ |
| Step 4 | Configure DVC storage (`/content/drive/MyDrive/ticketrouter-dvc`) | `[ ] PENDING` | `dvc remote list` shows `storage` -> Drive path | _Not yet executed_ |
| Step 5 | Inspect `params.yaml` and `dvc.yaml` in Colab | `[ ] PENDING` | Parameters verified matching project config | _Not yet executed_ |
| Step 6 | Run data preparation (`python -m src.prepare`) | `[ ] PENDING` | `data/prepared/train.csv` and `test.csv` generated; class counts printed | _Not yet executed_ |
| Step 7 | Run TF-IDF baseline (`python -m src.baseline`) | `[ ] PENDING` | `metrics/baseline.json` generated with actual run metrics | _Not yet executed_ |
| Step 8 | Configure MLflow tracking URI (`sqlite:////content/drive/...`) | `[ ] PENDING` | `MLFLOW_TRACKING_URI` set & directory verified | _Not yet executed_ |
| Step 9 | Train FastText-style model (`python -m src.train`) | `[ ] PENDING` | `metrics/fasttext.json` and `models/*` generated; actual metrics recorded | _Not yet executed_ |
| Step 10 | Run pipeline with DVC (`dvc repro`, `dvc status`, `dvc metrics show`) | `[ ] PENDING` | `dvc status` up to date; `dvc.lock` reflects actual run | _Not yet executed_ |
| Step 11 | Save and version experiment (`dvc push` & `git push origin main`) | `[ ] PENDING` | DVC objects pushed to Drive; metadata/metrics pushed to `origin/main` | _Not yet executed_ |
| Step 12 | Verify model artifact files (`config.json`, `model.pt`, `featurizer.json`) | `[ ] PENDING` | All 3 required inference files (+ `weights.npz`) exist with byte sizes | _Not yet executed_ |

---

## Scope Guardrail
- **Part 2 (FastAPI serving), Part 3 (React frontend), Part 4 (Pytest), Part 5 (CI/CD), Part 6 (Docker/Render), Part 7 (Evidently)**: Out of scope for Phase 1 / Part 1. Do not start until Part 1 is completed and approved.
