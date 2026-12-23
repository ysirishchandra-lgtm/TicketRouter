# TicketRouter — Final Presentation Guide & Faculty Demo Walkthrough

**Presenter**: Sirish Chandra Yellanki (`ysirishchandra-lgtm`)  
**Target Audience**: Faculty Evaluators & External Examiners  
**Local Presentation Hub**: Open `TicketRouter_Final_Presentation/00_START_HERE/Project_Links.html` in any browser before starting.

---

## 1. Before You Begin (2-Minute Checklist)

1. Warm up Render Free Tier instances 60 seconds early by opening `https://ticketrouter-api-i13s.onrender.com/health` and `https://sirish-ticketrouter-mlflow.onrender.com/health` so cold starts complete before the live demo.
2. Keep four browser tabs open cleanly:
   - Tab 1: Live Frontend (`https://ticketrouter-frontend-saj6.onrender.com`)
   - Tab 2: Live MLflow (`https://sirish-ticketrouter-mlflow.onrender.com` — pre-switched to `ticket-router` -> `Model training` -> `Runs`)
   - Tab 3: Swagger API Docs (`https://ticketrouter-api-i13s.onrender.com/docs`)
   - Tab 4: GitHub Actions & Repository (`https://github.com/ysirishchandra-lgtm/TicketRouter`)

---

## 2. Step-by-Step Walkthrough (16 Steps)

1. **Problem Statement**: Support teams waste time manually reading and forwarding customer tickets; TicketRouter automates queue classification and flags low-confidence tickets (`< 0.60`) for human review.
2. **Submit Synthetic Ticket**: Switch workspace role to `Customer` -> `Submit Ticket` and submit a billing complaint (e.g., `"Duplicate invoice charge on subscription"`).
3. **Inspect Live AI Output**: Point out the generated ticket number, predicted queue (`Billing and Payments`), confidence score, `needs_review` status, and model version (`5d633ed9...`).
4. **Manager Dashboard**: Switch role to `Manager` -> `Overview` to confirm total ticket counts and queue distribution charts update immediately from SQLite.
5. **All Tickets**: Open `All Tickets` to filter, search, and confirm reload persistence.
6. **Model Performance Page**: Open `Model Performance` (`#/model-performance`) and clarify that it reports offline evaluation on `4,257` held-out test records (`55.25%` accuracy, `53.31%` macro F1, `2,352` correct, `1,905` incorrect).
7. **Interactive Confusion Matrix**: Toggle `Counts` and `Percentages (%)`, hover over diagonal vs off-diagonal cells, highlight strong `Billing and Payments` F1 (`80.85%`), and show top misclassifications into `Technical Support`.
8. **Baseline vs FastText Comparison**: Explain why TF-IDF + Logistic Regression has slightly higher raw accuracy (`55.86%` vs `55.25%`) while PyTorch FastText achieves higher macro F1 (`53.31%` vs `49.57%`) across the six classes.
9. **Read-Only MLflow Dashboard**: Show all `6` historical `FINISHED` runs on Render (`ticketrouter-fasttext-unweighted-dim50-ng2` & `baseline-tfidf-logreg`), open Run `5d633ed9...` SVG epoch curves, and explain fail-closed `403` security.
10. **CI/CD & Docker**: Show green GitHub Actions workflow runs (`Backend validation` `14 passed`, `Frontend validation`, `Build and publish Docker image` to GHCR) and `model-v1.0.0` release.
11. **Evidently Monitoring**: Show the scheduled `monitor.yml` workflow (`08:00 AM IST` cron) and HTML drift report tracking privacy-safe `text_length`, `word_count`, and `queue`.
12. **Repository Attribution**: Show `original_source/`, `our_implementation/`, `notebooks/`, and `SOURCE_ATTRIBUTION.md` highlighting clear credit (`3611628`) and student work.
