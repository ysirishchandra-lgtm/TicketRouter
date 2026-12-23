# TicketRouter — Held-Out Model Evaluation & Confusion Matrix Guide

*(Optional Academic Enhancement Beyond the 8-Part Lab Manual)*

## 1. What Is a Confusion Matrix?

A confusion matrix is a `K x K` table (here `6 x 6` for six customer support queues) that compares each ticket's **actual ground-truth label** (rows) against the **model's predicted label** (columns):
- **Diagonal cells** (`row == column`) count **correct predictions** (`2,352 / 4,257` = `55.25%`).
- **Off-diagonal cells** (`row != column`) expose **exactly which support queues are confused with each other** and in which direction (`1,905` total errors).

Why does this matter for **Forward Deployed Engineering (FDE)**? Two models can have nearly identical overall accuracy (~55%), yet behave very differently operationally:
- A confusion matrix reveals that `Billing and Payments` reaches **`80.85%` F1** (`78.93%` recall), making high-confidence billing automation reliable.
- Conversely, `Product Support` -> `Technical Support` (`283` tickets) and `IT Support` -> `Technical Support` (`215` tickets) show where overlapping technical vocabulary and unweighted class imbalance pull tickets toward the largest queue.

---

## 2. How We Generated the Evaluation Artifacts

1. Recovered our untouched Part 1 PyTorch FastText checkpoint (`mlflow_run_id: 5d633ed9f5aa41cf964dc39866490364`) and held-out stratified `data/prepared/test.csv` (`4,257` records) from Google Drive DVC inside [notebooks/Additional_Model_Evaluation/TicketRouter_Confusion_Matrix.ipynb](../../notebooks/10_Confusion_Matrix/TicketRouter_Confusion_Matrix.ipynb).
2. Evaluated `TicketPredictor("models")` over every held-out test ticket using **raw argmax class predictions** (keeping the `0.60` `Manual Review` workflow threshold in a separate analysis rather than replacing predictions inside the 6-class matrix).
3. Verified bit-for-bit equality against [metrics/fasttext.json](../../metrics/fasttext.json) (`accuracy = 0.5525017618040874`, `macro_f1 = 0.5331219109404189`).
4. Exported sanitized aggregate artifacts under [experiment_results/model_evaluation/](../../experiment_results/model_evaluation/) and wired static verified JSON + PNG assets cleanly into the React **Model Performance** page (`frontend/src/pages/ModelPerformance.jsx`) without adding backend latency or retraining.
