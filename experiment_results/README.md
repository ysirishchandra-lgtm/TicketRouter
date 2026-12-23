# Experiment Results Archive (Safe Metadata & Evaluation Summary)

All large binary model weights (`model.pt`, `weights.npz`), raw prepared datasets (`train.csv`, `test.csv`), and canonical SQLite databases (`mlflow.db`, `ticketrouter.db`) remain excluded from Git history and persisted safely in Google Drive (`ticketrouter-dvc`, `ticketrouter-mlflow`) or GitHub Release `model-v1.0.0`.

## Directory Layout

- [baseline/](baseline/) — TF-IDF + Logistic Regression baseline metrics (`accuracy: 55.86%`, `macro_f1: 49.57%`)
- [fasttext/](fasttext/) — PyTorch FastText held-out test (`accuracy: 55.25%`, `macro_f1: 53.31%`) & validation (`val_accuracy: 54.37%`, `best_val_macro_f1: 52.72%`, `best_epoch: 10`) metrics
- [mlflow/](mlflow/) — Verified summary of all `6` MLflow `ticket-router` runs (`3` baseline + `3` FastText)
- [dvc/](dvc/) — Read-only snapshot copies of `dvc.yaml`, `dvc.lock`, and `params.yaml` *(canonical operational files remain at repository root)*
- [model_evaluation/](model_evaluation/) — Genuine `6 x 6` held-out confusion matrix, classification report, model comparison, high-res PNG heatmaps, and `0.60` threshold analysis (`N = 4,257`)
- [model_artifact_manifest.json](model_artifact_manifest.json) — File sizes, MD5, SHA-256 checksums, and provenance links for all model and dataset artifacts

## Model Comparison Snapshot (`4,257` Held-Out Test Records)

| Model | Val Accuracy | Val Macro-F1 | Held-Out Test Accuracy | Held-Out Test Macro-F1 | Training Time |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TF-IDF + Logistic Regression** (`284fc18f...`) | N/A | N/A | **`55.86%`** (`0.5586`) | `49.57%` (`0.4957`) | `27.05s` |
| **PyTorch FastText (EmbeddingBag)** (`5d633ed9...`) | `54.37%` | `52.72%` | `55.25%` (`0.5525`) | **`53.31%`** (`0.5331`) | `162.44s` |

The classical baseline achieved slightly higher raw accuracy (`55.86%` vs `55.25%`), whereas PyTorch FastText achieved a `+3.74` percentage-point higher **macro F1-score** (`53.31%` vs `49.57%`), demonstrating better class-level balance across the six support queues.
