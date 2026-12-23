# TicketRouter — Hybrid Google Antigravity + Google Colab + GitHub Workflow (Part 1)

## 1. Hybrid Architecture & Responsibilities

This project uses a strict separation of concerns between local orchestration and cloud ML execution:

| Environment | Role & Responsibilities | Strict Boundaries |
| :--- | :--- | :--- |
| **Google Antigravity (Local Workspace)** | Repository initialization, Git remote & branch synchronization, static code/config inspection, documentation, progress tracking (`PART_1_PROGRESS.md`), and session continuity (`SESSION_HANDOVER.md`). | **No local ML training**, **no local dataset/model generation**, **no unnecessary local Python package installs**. |
| **Google Colab (Cloud Runtime)** | Installing ML dependencies (`requirements.txt`), preparing datasets (`src.prepare`), running TF-IDF baseline (`src.baseline`), training PyTorch FastText (`src.train`), executing DVC (`dvc repro`, `dvc push`), and logging to MLflow. | Must clone and push to `ysirishchandra-lgtm/TicketRouter` (`origin`), never `scott2srikanth1/ticketrouter` (`upstream`). |
| **Google Drive (Persistent Storage)** | Persistent DVC remote (`/content/drive/MyDrive/ticketrouter-dvc`) and MLflow backend database (`/content/drive/MyDrive/ticketrouter-mlflow/mlflow.db`) + artifacts (`/content/drive/MyDrive/ticketrouter-mlflow/artifacts`). | Mounted inside Colab at `/content/drive`. Never commit Drive paths containing secrets. |
| **GitHub (`origin` & `upstream`)** | `origin` (`https://github.com/ysirishchandra-lgtm/TicketRouter.git`) holds student-owned source code, DVC metadata (`dvc.yaml`, `dvc.lock`), metrics, and documentation. `upstream` (`https://github.com/scott2srikanth1/ticketrouter.git`) is read-only reference. | `upstream` push URL is locked to `no_push`. Never commit `.env`, tokens, `data/prepared/`, `models/`, or `mlflow.db`. |

---

## 2. Repository & Git Configuration State

- **Local Workspace**: `C:\Users\User\Desktop\TicketRouter`
- **Active Branch**: `main` (tracking `origin/main`)
- **Remotes**:
  - `origin`: `https://github.com/ysirishchandra-lgtm/TicketRouter.git` (fetch & push)
  - `upstream`: `https://github.com/scott2srikanth1/ticketrouter.git` (fetch), `no_push` (push disabled locally)
- **Preserved Upstream Commit**: `3611628bc1ecdb41c980941c1015015a6ef9b8a7` (`Add HTTPX dependency for API integration tests`)
- **Upstream Tag Present Locally**: `model-v1.0.0` (`220a664034b85f4026b886bd102ca45e2dd27eda`) — not pushed as a GitHub Release yet (Part 5/6).

---

## 3. ML Pipeline & Dependency Summary (Inspected from Source)

### Pipeline Stages (`dvc.yaml` + `params.yaml`)
1. **`prepare` (`python -m src.prepare`)**
   - Reads `params.yaml -> data` (`source: tickets`, `test_size: 0.2`, `seed: 42`).
   - Downloads `Tobi-Bueck/customer-support-tickets` via Hugging Face `datasets`.
   - Filters `language == "en"` and 6 queues: `Technical Support`, `Product Support`, `Customer Service`, `IT Support`, `Billing and Payments`, `Returns and Exchanges`.
   - Cleans `subject` + `body`, removes empty records, deduplicates by whitespace-normalized lowercase `dedup_key`, and runs a stratified 80/20 split into `data/prepared/train.csv` and `data/prepared/test.csv`.
2. **`baseline` (`python -m src.baseline`)**
   - Reads `data/prepared/train.csv` and `data/prepared/test.csv`.
   - Initializes MLflow via `src/tracking.py` (`experiment="ticket-router"`).
   - Trains `TfidfVectorizer(ngram_range=(1, 2), min_df=2)` + `LogisticRegression(max_iter=1000)` under run `baseline-tfidf-logreg`.
   - Logs `accuracy`, `macro_f1`, `train_seconds` to MLflow and writes `metrics/baseline.json`.
3. **`train` (`python -m src.train`)**
   - Reads `params.yaml -> features` (`ngrams: 2`, `min_count: 2`, `buckets: 200000`) and `train` (`dim: 50`, `epochs: 10`, `lr: 0.5`, `batch_size: 32`, `seed: 42`, `class_weighting: false`).
   - Splits `data/prepared/train.csv` 80/20 stratified (`random_state=42`) into train/validation subsets.
   - Fits `Featurizer` (`src/features.py`: `[a-z0-9]+` regex tokenization, `UNK=0`, `zlib.crc32` hashed word bigrams) **only on the training split**.
   - Trains `FastText` (`src/model.py`: `nn.EmbeddingBag(mode="mean")` + `nn.Linear`) on CPU with `SGD(lr=0.5)`, `CrossEntropyLoss(reduction="sum")`, and linear `LambdaLR`.
   - Logs parameters and per-epoch metrics to MLflow run `ticketrouter-fasttext-unweighted-dim50-ng2`.
   - Restores the best validation `macro_f1` checkpoint, evaluates on `test.csv`, and writes `models/model.pt`, `models/weights.npz`, `models/featurizer.json`, `models/config.json`, and `metrics/fasttext.json`.

### Key Dependencies (`requirements.txt` + `requirements-serve.txt`)
- ML & Tracking: `torch>=2.3`, `pandas>=2.2`, `scikit-learn>=1.5`, `pyyaml>=6.0`, `datasets>=2.20`, `mlflow>=3.0`, `dvc>=3.50`, `evidently>=0.7`
- Testing & Lint: `httpx>=0.27`, `pytest>=8.0`, `ruff>=0.6`
- Serving: `fastapi>=0.110`, `uvicorn[standard]>=0.29`, `pydantic>=2.6`, `numpy>=1.26`
- Note: Checked-in `metrics/baseline.json` (`accuracy: 0.5586`, `macro_f1: 0.4957`), `metrics/fasttext.json` (`accuracy: 0.5525`, `macro_f1: 0.5331`), and `dvc.lock` belong to the upstream author's original run and must NOT be treated as our own execution results.

---

## 4. Compatibility Issues & Risk Analysis (Dependency, DVC, MLflow, Colab)

1. **Hardcoded Instructor Repository URLs & Colab Folder Casing**
   - `TicketRouter_Recovery.ipynb`, `config/runtime.yaml`, and Lab Manual Step 1 reference `https://github.com/scott2srikanth1/ticketrouter.git`.
   - In Colab, clone **your** repo explicitly into `/content/ticketrouter` (`!git clone https://github.com/ysirishchandra-lgtm/TicketRouter.git /content/ticketrouter`) because omitting the target path creates `/content/TicketRouter` (capitalized) while scripts/configs expect `/content/ticketrouter`.
2. **Dependency Resolver & Runtime Restart Risk in Colab (`requirements.txt`)**
   - `requirements.txt` specifies an upper-unbounded `pandas>=2.2` and `evidently>=0.7`, whereas `requirements-monitor.txt` (and commit `14df876`) pins `pandas>=2.2,<3.0` and `evidently==0.7.23`.
   - Installing `mlflow>=3.0`, `dvc>=3.50`, and `datasets>=2.20` in Colab frequently upgrades pre-imported libraries (`numpy`, `pandas`, `pyarrow`, `fsspec`, `packaging`, `protobuf`).
   - **Mitigation**: Immediately after `pip install -r requirements.txt` (Step 3), restart the Colab runtime (`Runtime -> Restart session`) if pip reports upgrades to pre-loaded packages, then verify imports before running Step 6.
3. **Pre-existing Upstream `dvc.lock` vs Empty Personal Drive Remote**
   - The repo ships with upstream `dvc.lock` (`models` listed with `nfiles: 5`), while `data/prepared/` and `models/` are gitignored and your personal Google Drive `/content/drive/MyDrive/ticketrouter-dvc` starts empty.
   - `dvc status` in Step 4 will report missing data/models until you execute the pipeline, and `dvc repro` in Step 10 may re-run stages and regenerate `dvc.lock` (`src/train.py` currently writes 4 files in `models/`: `model.pt`, `weights.npz`, `featurizer.json`, `config.json`). Do NOT use `dvc commit` to mask mismatches; run `dvc repro` cleanly.
4. **MLflow SQLite Over Google Drive FUSE (`src/tracking.py`)**
   - `src/tracking.py` defaults to `sqlite:////content/drive/MyDrive/ticketrouter-mlflow/mlflow.db`.
   - Step 2 (`mkdir -p /content/drive/MyDrive/ticketrouter-mlflow/artifacts`) must run **before** Step 7 (`python -m src.baseline`), otherwise SQLite fails to open the parent directory.
   - Google Drive FUSE mounts can occasionally trigger SQLite `database is locked` errors or slight sync delays. Keep a single active writer; if locking occurs, track to `/tmp/mlflow.db` during training and copy to Drive after the run finishes.
   - Because `src/baseline.py` and `src/train.py` log only params/metrics via `mlflow.log_*` (no `mlflow.log_artifact`), local `./mlruns` stays empty/minimal and gitignored.
5. **Colab Git Push Authentication in Step 11**
   - Colab has no access to your Windows Git Credential Manager. Running `!git push origin main` from Colab will fail unless authenticated via a runtime-only Colab Secret (`GITHUB_TOKEN` fine-grained PAT scoped strictly to `ysirishchandra-lgtm/TicketRouter`) configured only in volatile memory/git credential cache—**never** commit a token into `.git/config`, `.dvc/config`, or notebook cells. Alternatively, sync changed `dvc.lock` and `metrics/*.json` back to Antigravity and push from your local authenticated Git client.
6. **CPU Execution Alignment**
   - `src/train.py` and `src/model.py` execute strictly on CPU (no `.to(device)` calls), matching `app/predictor.py` (`map_location="cpu"`). Standard Colab CPU runtime works cleanly without CUDA overhead.
7. **Live Hugging Face Dataset Determinism**
   - `src/prepare.py` loads `Tobi-Bueck/customer-support-tickets` without a pinned commit revision. Upstream dataset edits can change row counts, MD5 hashes, and resulting metrics relative to upstream `metrics/*.json`.
8. **GitHub Actions CI Expectation (`model-v1.0.0` Release Asset)**
   - `.github/workflows/ci.yml` runs `backend-ci` and `frontend-ci` on every push to `main`, followed by `docker-build-push` which attempts `gh release download model-v1.0.0 --pattern "ticketrouter-model-v1.zip"`. That release asset does not exist on `ysirishchandra-lgtm/TicketRouter` until Part 5/6; CI failures in `docker-build-push` during Part 1 are expected and do not block Part 1.

---

## 5. Google Colab Execution Plan — Part 1 (Steps 1 to 12)

> Execute these cells in Google Colab **only after approval**. Record actual outputs and screenshots in `PART_1_PROGRESS.md`.

### Step 1 — Open Google Colab and Clone Your Repository
```python
%cd /content
!git clone https://github.com/ysirishchandra-lgtm/TicketRouter.git /content/ticketrouter
%cd /content/ticketrouter
!git remote add upstream https://github.com/scott2srikanth1/ticketrouter.git
!git remote set-url --push upstream no_push
!git status --short --branch
!find . -maxdepth 2 -type f | sort | head -n 80
```
- **Verify**: Branch is `main`, `origin` points to `ysirishchandra-lgtm/TicketRouter.git`.

### Step 2 — Mount Google Drive for DVC and MLflow Persistence
```python
from google.colab import drive
drive.mount('/content/drive')

!mkdir -p /content/drive/MyDrive/ticketrouter-dvc
!mkdir -p /content/drive/MyDrive/ticketrouter-mlflow/artifacts
```
- **Verify**: Drive mounted and both directories exist under `/content/drive/MyDrive/`.

### Step 3 — Install Project Dependencies
```python
%cd /content/ticketrouter
!python -m pip install --upgrade pip
!pip install -r requirements.txt
```
- **Verify & Recovery**: If pip upgrades pre-imported packages (`numpy`, `pandas`, `pyarrow`, `fsspec`), **restart the Colab runtime** (`Runtime -> Restart session`), re-`%cd /content/ticketrouter`, and verify `import torch, pandas, sklearn, yaml, datasets, mlflow, dvc`.

### Step 4 — Configure DVC Storage
```python
%cd /content/ticketrouter
!dvc remote modify storage url /content/drive/MyDrive/ticketrouter-dvc
!dvc remote list
!dvc status
```
- **Verify**: `storage` points to `/content/drive/MyDrive/ticketrouter-dvc`. Note any expected missing cache/outputs from upstream `dvc.lock` before running `prepare`/`train`.

### Step 5 — Inspect Experiment Parameters and Pipeline
```python
%cd /content/ticketrouter
!cat params.yaml
!cat dvc.yaml
```
- **Verify**: Confirm `source: tickets`, `test_size: 0.2`, `seed: 42`, `ngrams: 2`, `min_count: 2`, `buckets: 200000`, `dim: 50`, `epochs: 10`, `lr: 0.5`, `batch_size: 32`, `class_weighting: false`.

### Step 6 — Run Data Preparation
```python
%cd /content/ticketrouter
!python -m src.prepare
!ls -lh data/prepared
```
```python
import pandas as pd
train = pd.read_csv("data/prepared/train.csv")
test = pd.read_csv("data/prepared/test.csv")
print("Train:", train.shape, "Test:", test.shape)
print("\nTrain labels:\n", train["label"].value_counts())
print("\nSample:\n", train.head(3))
```
- **Verify**: `data/prepared/train.csv` and `test.csv` exist with 6 support queues and no missing/empty texts.

### Step 7 — Run the TF-IDF Baseline
```python
%cd /content/ticketrouter
!python -m src.baseline
!cat metrics/baseline.json
```
- **Verify**: Capture actual `accuracy`, `macro_f1`, and `train_seconds` from your run.

### Step 8 — Configure MLflow Tracking
```python
import os
from pathlib import Path

Path("/content/drive/MyDrive/ticketrouter-mlflow").mkdir(parents=True, exist_ok=True)
os.environ["MLFLOW_TRACKING_URI"] = (
    "sqlite:////content/drive/MyDrive/ticketrouter-mlflow/mlflow.db"
)
print("MLFLOW_TRACKING_URI =", os.environ["MLFLOW_TRACKING_URI"])
```
- **Verify**: URI prints cleanly and `/content/drive/MyDrive/ticketrouter-mlflow` exists.

### Step 9 — Train the FastText-Style Model
```python
%cd /content/ticketrouter
!python -m src.train
!cat metrics/fasttext.json
!ls -lh models
```
- **Verify**: Capture epoch logs, `best_epoch`, `best_val_macro_f1`, test `accuracy`, and test `macro_f1` from your actual run.

### Step 10 — Run the Pipeline with DVC
```python
%cd /content/ticketrouter
!dvc repro
!dvc status
!dvc metrics show
```
- **Verify**: `dvc status` shows `Data and pipelines are up to date.` (or confirm exact stage outcomes and updated `dvc.lock`).

### Step 11 — Save and Version the Experiment (Safe Push to `origin` Only)
```python
%cd /content/ticketrouter
!dvc push
!git status --short
!dvc status
```
- Before staging, inspect `.dvc/config` (`git diff .dvc/config`) to ensure zero credentials or local secrets exist.
- Stage only intended metadata/metrics/source files (do NOT force-add `data/prepared/` or `models/`):
  ```bash
  git add dvc.yaml dvc.lock params.yaml .dvc/config metrics/baseline.json metrics/fasttext.json
  git commit -m "Track TicketRouter Part 1 ML pipeline outputs"
  ```
- Push safely to `origin main` (either using Colab Secrets fine-grained token in transient auth config without persisting it in `.git/config`, or by syncing `dvc.lock` + `metrics/*.json` to local Antigravity and running `git push origin main`).

### Step 12 — Verify Model Artifact Files
```python
%cd /content/ticketrouter
from pathlib import Path
for name in ["config.json", "model.pt", "featurizer.json", "weights.npz"]:
    p = Path("models") / name
    print(name, "FOUND" if p.exists() else "MISSING",
          f"{p.stat().st_size:,} bytes" if p.exists() else "")
```
- **Verify**: `config.json`, `model.pt`, and `featurizer.json` (plus `weights.npz`) exist under `models/` with non-zero byte sizes.

---

## 6. Execution Log (Phase 1 — Antigravity & GitHub Initialization)

| Step | Action / Command | Outcome | Notes / Fixes |
| :--- | :--- | :--- | :--- |
| 1 | `Get-Location; Get-ChildItem -Force; git --version` | Passed (`exit 0`) | Workspace empty at `C:\Users\User\Desktop\TicketRouter`; `git version 2.56.1.windows.2` installed. |
| 2 | `git config --list --show-origin; gh auth status; python --version` | Partial (`exit 1`) | Git user `ysirishchandra-lgtm` configured with `credential.helper=manager`; `gh` CLI absent; local `python` is Windows Store stub (not used). |
| 3 | `git ls-remote https://github.com/ysirishchandra-lgtm/TicketRouter.git` & `upstream` | Passed (`exit 0`, unsandboxed) | Sandbox blocks DNS; retried unsandboxed. `origin` verified empty (0 refs); `upstream/main` at `3611628bc1ecdb41c980941c1015015a6ef9b8a7`. |
| 4 | `Invoke-RestMethod https://api.github.com/repos/ysirishchandra-lgtm/TicketRouter` | Rate-limited (`403`) | Unauthenticated GitHub REST API rate-limited on IP; verified destination state via Git protocol (`git ls-remote` + `--dry-run`) instead. |
| 5 | `git clone --origin upstream https://github.com/scott2srikanth1/ticketrouter.git .` | Passed (`exit 0`, unsandboxed) | Cloned directly into workspace root without nested folder; full history & tag `model-v1.0.0` preserved. |
| 6 | `git remote add origin https://github.com/ysirishchandra-lgtm/TicketRouter.git` & `git remote set-url --push upstream no_push` | Passed (`exit 0`) | Both remotes configured; accidental pushes to `upstream` blocked locally. |
| 7 | `git push --dry-run origin main` | Passed (`exit 0`, unsandboxed) | Verified GitHub auth & write permission (`* [new branch] main -> main`). |
| 8 | `git push -u origin main` + `git ls-remote origin` | Passed (`exit 0`, unsandboxed) | Pushed preserved `main` (`3611628bc1ecdb41c980941c1015015a6ef9b8a7`) to `origin/main` without force-push; verified remote SHA match. |
| 9 | Read & analyzed pipeline, DVC, MLflow, Colab recovery, and CI files | Completed | Documented full ML pipeline and 8 compatibility risks above. |
| 10 | Created `docs/ANTIGRAVITY_COLAB_WORKFLOW.md`, `PART_1_PROGRESS.md`, `SESSION_HANDOVER.md` | Completed | Screenshots: None yet (Google Colab Steps 1–12 pending execution). |
