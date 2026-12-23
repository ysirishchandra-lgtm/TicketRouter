# TicketRouter — Experiment Results & Evaluation Gallery

Verified offline experiment artifacts across `21,283` cleaned English tickets (`17,026` train / `4,257` held-out test across `6` queues).

---

## 1. Baseline vs PyTorch FastText Model Comparison

| Metric | TF-IDF + Logistic Regression | PyTorch FastText (`EmbeddingBag`) |
| :--- | :---: | :---: |
| **Test Accuracy** | **55.86%** (`0.558609`) | 55.25% (`0.552502`) |
| **Macro F1-Score** | 49.57% (`0.495720`) | **53.31%** (`0.533122`) |
| **Macro Precision** | — | **56.10%** (`0.560953`) |
| **Macro Recall** | — | **51.76%** (`0.517611`) |
| **Weighted F1-Score** | — | **54.74%** (`0.547374`) |
| **Correct / Incorrect (`N = 4,257`)** | — | **2,352 / 1,905** |
| **Confusion Matrix Available** | No (unserialized baseline model) | **Yes** |

> The baseline model has slightly higher accuracy. FastText has better average F1-score across the six categories.

---

## 2. PyTorch FastText Confusion Matrices (`4,257` Held-Out Test Tickets)

<table>
  <tr>
    <td align="center"><b>Raw Counts &amp; Recall Grid</b></td>
    <td align="center"><b>Row-Normalized Percentages (%)</b></td>
  </tr>
  <tr>
    <td width="50%"><img src="model_evaluation/fasttext_confusion_matrix.png" alt="FastText Confusion Matrix" width="100%" /></td>
    <td width="50%"><img src="model_evaluation/fasttext_normalized_matrix.png" alt="Normalized FastText Confusion Matrix" width="100%" /></td>
  </tr>
</table>

---

## 3. Class-Wise Performance (`4,257` Held-Out Test Records)

| Category | Precision | Recall | F1-Score | Test Samples |
| :--- | :---: | :---: | :---: | :---: |
| **Billing and Payments** | `82.86%` | `78.93%` | `80.85%` | `484` |
| **Customer Service** | `48.79%` | `47.90%` | `48.34%` | `714` |
| **IT Support** | `52.69%` | `41.45%` | `46.40%` | `567` |
| **Product Support** | `48.25%` | `45.03%` | `46.58%` | `886` |
| **Returns and Exchanges** | `48.95%` | `29.91%` | `37.14%` | `234` |
| **Technical Support** | `55.03%` | `67.35%` | `60.57%` | `1,372` |

---

## 4. Confidence Threshold Analysis (`0.60` Manual Review Rule)

| Metric | Auto-Routed (`confidence >= 0.60`) | Escalated to Manual Review (`confidence < 0.60`) |
| :--- | :---: | :---: |
| **Ticket Count (% Share)** | `2,348` (`55.16%`) | `1,909` (`44.84%`) |
| **Raw Accuracy on Split** | **68.57%** | `38.87%` |

---

## 5. Artifact Directory Structure

- `baseline/` — [baseline_metrics.json](baseline/baseline_metrics.json)
- `fasttext/` — [fasttext_metrics.json](fasttext/fasttext_metrics.json), [fasttext_validation_v1.json](fasttext/fasttext_validation_v1.json)
- `mlflow/` — [runs_summary.json](mlflow/runs_summary.json) (`6` `FINISHED` historical runs)
- `dvc/` — [dvc.yaml](dvc/dvc.yaml), [dvc.lock](dvc/dvc.lock), [params.yaml](dvc/params.yaml)
- `model_evaluation/` — [fasttext_confusion_matrix.json](model_evaluation/fasttext_confusion_matrix.json), [fasttext_classification_report.json](model_evaluation/fasttext_classification_report.json), [model_comparison.json](model_evaluation/model_comparison.json), PNG matrices
- High-res presentation matrix: [assets/evaluation/fasttext-confusion-matrix.png](../assets/evaluation/fasttext-confusion-matrix.png)
