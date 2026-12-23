# TicketRouter — Held-Out Confusion Matrix & Evaluation Results

**Model Version (`mlflow_run_id`)**: `5d633ed9f5aa41cf964dc39866490364` (`PyTorch FastText EmbeddingBag`)  
**Dataset Split**: `4,257` held-out test records (`Tobi-Bueck/customer-support-tickets`, `20%` stratified, `seed=42`)  
**Timestamp**: `2026-12-23T17:11:06.793233+00:00`  
**Artifact Bundle**: [../experiment_results/model_evaluation/](../../experiment_results/model_evaluation/)

---

## 1. Overall Held-Out Metrics (FastText vs Baseline)

| Metric | TF-IDF + Logistic Regression (`284fc18f...`) | PyTorch FastText (`5d633ed9...`) |
| :--- | :--- | :--- |
| **Test Accuracy** | **`55.86%`** (`0.558609`) | `55.25%` (`0.552502`, `2,352 / 4,257` correct) |
| **Macro F1-Score** | `49.57%` (`0.495720`) | **`53.31%`** (`0.533122`) |
| **Macro Precision** | — | `56.10%` (`0.560953`) |
| **Macro Recall** | — | `51.76%` (`0.517611`) |
| **Weighted F1-Score** | — | `54.74%` (`0.547374`) |
| **Validation Accuracy / Macro-F1** | N/A | `54.37%` / `52.72%` (`best_epoch=10`) |
| **Confusion Matrix Available** | No *(pipeline not serialized by `src/baseline.py`)* | **Yes (`6 x 6` verified)** |

The baseline achieved slightly higher overall test accuracy, whereas FastText achieved higher macro F1 (`+3.74` points), indicating stronger class-averaged performance across the six queues.

---

## 2. Raw 6 &times; 6 Confusion Matrix (`N = 4,257`)

*(Rows = Actual Support Queue, Columns = Predicted Support Queue; exact order from `models/config.json`)*

| Actual \ Predicted | Billing &amp; Pay | Customer Svc | IT Support | Product Supp | Returns &amp; Exch | Technical Supp | Support |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Billing and Payments** | **382** *(78.9%)* | 36 | 8 | 14 | 5 | 39 | **484** |
| **Customer Service** | 24 | **342** *(47.9%)* | 34 | 125 | 16 | 173 | **714** |
| **IT Support** | 8 | 46 | **235** *(41.4%)* | 56 | 7 | 215 | **567** |
| **Product Support** | 12 | 123 | 51 | **399** *(45.0%)* | 18 | 283 | **886** |
| **Returns and Exchanges** | 15 | 39 | 16 | 49 | **70** *(29.9%)* | 45 | **234** |
| **Technical Support** | 20 | 115 | 102 | 184 | 27 | **924** *(67.3%)* | **1,372** |

---

## 3. Per-Class Classification Metrics

| Support Queue | Precision | Recall | F1-Score | Support |
| :--- | ---: | ---: | ---: | ---: |
| **Billing and Payments** | `82.86%` | `78.93%` | **`80.85%`** | `484` |
| **Technical Support** | `55.03%` | `67.35%` | `60.57%` | `1,372` |
| **Customer Service** | `48.79%` | `47.90%` | `48.34%` | `714` |
| **Product Support** | `48.25%` | `45.03%` | `46.58%` | `886` |
| **IT Support** | `52.69%` | `41.45%` | `46.40%` | `567` |
| **Returns and Exchanges** | `48.95%` | `29.91%` | `37.14%` | `234` |

---

## 4. Most Confused Queue Pairs & Confidence Threshold Effect

- **Top Confusions**:
  1. `Product Support` -> `Technical Support`: `283` tickets (`31.94%` of actual `886`)
  2. `IT Support` -> `Technical Support`: `215` tickets (`37.92%` of actual `567`)
  3. `Technical Support` -> `Product Support`: `184` tickets (`13.41%` of actual `1,372`)
  4. `Customer Service` -> `Technical Support`: `173` tickets (`24.23%` of actual `714`)
- **Why `0.60` Manual Review Works**: Evaluating confidence on the same `4,257` held-out tickets shows that high-confidence predictions (`>= 0.60`, `2,348` tickets / `55.16%`) reach **`68.57%` accuracy**, while low-confidence predictions (`< 0.60`, `1,909` tickets / `44.84%`) drop to **`38.87%` raw accuracy** and are therefore diverted to `Manual Review`.
- **Visualizations**:
  - Raw Matrix PNG: [../experiment_results/model_evaluation/fasttext_confusion_matrix.png](../../experiment_results/model_evaluation/fasttext_confusion_matrix.png)
  - Normalized Matrix PNG: [../experiment_results/model_evaluation/fasttext_normalized_matrix.png](../../experiment_results/model_evaluation/fasttext_normalized_matrix.png)
