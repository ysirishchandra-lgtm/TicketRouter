# TF-IDF + Logistic Regression Baseline Results

- **Run ID (`ticket-router` MLflow)**: `284fc18f63114da29c0e720844d46f8c`
- **Implementation**: [../../src/baseline.py](../../src/baseline.py) (`TfidfVectorizer(ngram_range=(1, 2), min_df=2)` + `LogisticRegression(max_iter=1000)`)
- **Dataset Split**: `17,026` training tickets -> `4,257` held-out test tickets (`6` queues)

## Verified Held-Out Test Metrics ([baseline_metrics.json](baseline_metrics.json))

| Metric | Value |
| :--- | :--- |
| **Test Accuracy** | `0.5586093493070238` (`55.86%`) |
| **Macro F1-Score** | `0.49571954685422126` (`49.57%`) |
| **Training Duration** | `27.0539s` (`24.46s` in Colab MLflow run) |

> **Confusion Matrix Availability**: Serialized scikit-learn pipeline weights and per-sample baseline test predictions were not persisted during training (`src/baseline.py` writes aggregate metrics only). Per rules against retraining or reconstructing matrices from summary scores, its aggregate metrics are displayed alongside the note of matrix unavailability.
