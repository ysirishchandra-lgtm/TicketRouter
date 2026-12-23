# PyTorch FastText Model Results

- **Production Run ID (`ticket-router` MLflow)**: `5d633ed9f5aa41cf964dc39866490364`
- **Implementation**: [../../src/train.py](../../src/train.py), [../../src/features.py](../../src/features.py), [../../src/model.py](../../src/model.py)
- **Parameters**: `dim=50`, `ngrams=2`, `min_count=2`, `buckets=200000`, `num_embeddings=204438`, `epochs=10`, `lr=0.5`, `batch_size=32`, `class_weighting=false`, `seed=42`

## Validation vs Held-Out Test Metrics ([fasttext_metrics.json](fasttext_metrics.json))

| Evaluation Split | Accuracy | Macro F1-Score | Best Epoch / Loss |
| :--- | :--- | :--- | :--- |
| **Validation Split (20% of train, MLflow logged)** | `0.543746330005872` (`54.37%`) | `0.5271659133906895` (`52.72%`) | Epoch `10` (`train_loss=0.456295`) |
| **Held-Out Test Split (4,257 tickets, `metrics/fasttext.json`)** | `0.5525017618040874` (`55.25%`) | `0.5331219109404189` (`53.31%`) | Evaluated independently (`6 x 6` matrix verified) |

> Validation and held-out test metrics are kept strictly separate and never merged into historical MLflow records.
