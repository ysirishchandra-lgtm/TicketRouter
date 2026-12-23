# TicketRouter — Model Release Preparation & Verification Notes (Deferred to Part 6)

> **Status (Updated after Part 6)**:
> - Archive preparation (`release/ticketrouter-model-v1.zip`, `37,842,028` bytes, SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`) was verified in Part 5 and extracted locally into `models/` in Part 6 for **Docker Desktop** image building and **public GHCR publication** (`ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`, `sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`).
> - **GitHub Release `model-v1.0.0`**: Still unpublished (`0` releases on `ysirishchandra-lgtm/TicketRouter`), so the automated GitHub Actions `Build and publish Docker image` job remains pending on `Download production model release` while Render deploys cleanly from our verified Docker Desktop GHCR image.

---

## 1. Verified Part 1 Trained Artifacts (Drive DVC Remote)

- **DVC Manifest**: `/content/drive/MyDrive/ticketrouter-dvc/files/md5/8c/ef1d232fe38ac7feb5b04fe1165712.dir`
- **MLflow Run ID**: `5d633ed9f5aa41cf964dc39866490364` (`ticketrouter-fasttext-unweighted-dim50-ng2`)
  - `val_accuracy`: `0.5437` (`0.543746330005872`) | `best_val_macro_f1`: `0.5272` (`0.5271659133906895`) | `train_loss`: `0.4563` | `best_epoch`: `10` | `train_seconds`: `138.25s`
- **MLflow Baseline Run ID**: `284fc18f63114da29c0e720844d46f8c` (`baseline-tfidf-logreg`)
  - `accuracy`: `0.5586` (`0.5586093493070238`) | `macro_f1`: `0.4957` (`0.49571954685422126`) | `train_seconds`: `24.46s`

| File | Raw Size (bytes) | MD5 Checksum |
| :--- | :--- | :--- |
| `config.json` | `407` | `5d861d08ade2c61116e4d99bfedb222e` |
| `featurizer.json` | `77,133` | `48542a46b20782647c08eea007c2a56d` |
| `model.pt` | `40,890,895` | `970e51e73d249538f02070845dc555b6` |
| `weights.npz` | `40,889,592` *(not needed in serving ZIP)* | `4cfae84fd0ce532597197001ea0b540d` |

---

## 2. Verified Release ZIP Specification (For Part 6)

- **Expected Release Tag**: `model-v1.0.0`
- **Expected Asset Name**: `ticketrouter-model-v1.zip`
- **Archive Structure**: Flat root (`config.json`, `model.pt`, `featurizer.json`) matching `unzip -o release/ticketrouter-model-v1.zip -d models` in [.github/workflows/ci.yml](../../.github/workflows/ci.yml).
- **Verified Colab Build**: `37,842,028` bytes, SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`.
- **Extracted Smoke Test**: `TicketPredictor` loaded cleanly from `/tmp/verify_release_models`, returning `Billing and Payments` (`confidence: 1.0`, `inference_latency_ms: 0.62 ms`).
- **Licensing Note**: Upstream dataset `Tobi-Bueck/customer-support-tickets` carries `CC-BY-NC-4.0` (Attribution-NonCommercial 4.0 International).
