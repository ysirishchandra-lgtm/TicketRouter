# TicketRouter — Viva & Presentation Preparation Guide

Student-friendly technical reference covering core concepts, 30+ expected viva questions, presentation scripts (30s / 2min / 5min), and Part 1–8 walkthroughs.

---

## 1. Presentation Scripts

### 30-Second Introduction
> "Hi, I am Sirish Chandra Yellanki. My project is **TicketRouter**, an end-to-end FDE + MLOps platform that automatically classifies customer support tickets into six support queues using a PyTorch FastText-style model served through FastAPI and React. High-confidence predictions route automatically, while tickets below `0.60` confidence go to `Manual Review`. The entire workflow integrates DVC, MLflow, Pytest, GitHub Actions CI/CD, Docker on GHCR, Render cloud hosting, and Evidently AI drift monitoring."

### 2-Minute Project Explanation
> "Support desks receive thousands of customer complaints daily, and manual triage delays resolution. TicketRouter solves this by combining **Forward Deployed Engineering** (designing the live workflow with a customer submission portal, manager analytics dashboard, and a `0.60` safety fallback to Manual Review) with **MLOps** (reproducibility and lifecycle automation).
> We prepared `21,283` deduplicated English customer tickets across six queues from `Tobi-Bueck/customer-support-tickets`, tracked via **DVC** in Google Drive. We trained and compared a classical **TF-IDF + Logistic Regression** baseline (`55.86%` accuracy, `49.57%` macro-F1) against a **PyTorch FastText** model using `EmbeddingBag` and CRC32-hashed word bigrams (`55.25%` held-out accuracy, `53.31%` macro-F1, `0.46 ms` median CPU latency), logging all six runs to **MLflow**.
> We exposed the trained model via **FastAPI** and SQLite, connected it to a **React + Vite** UI with an interactive **Model Performance & Confusion Matrix** page, verified `11` original tests plus evaluation/security checks with **Pytest**, containerized it via **Docker** and **GitHub Container Registry**, deployed to **Render Free tier**, published a separate read-only **MLflow dashboard**, and scheduled daily **Evidently AI** drift monitoring in GitHub Actions."

### 5-Minute Presentation Script Outline
1. **0:00–0:45 — Problem & FDE Mindset**: Why accuracy alone isn't enough; why support teams need confidence scores, top-3 guesses, `< 50 ms` CPU inference, and a `Manual Review` safety valve.
2. **0:45–1:45 — Data & Models (Part 1)**: `21,283` tickets (`17,026` train / `4,257` test), 6 queues, TF-IDF baseline vs PyTorch FastText (`204,438` embeddings, `dim=50`, `10` epochs), DVC & MLflow tracking (`5d633ed9...`), why `macro_f1` beats baseline (`53.31%` vs `49.57%`) and why raw accuracy is `~55%` (overlapping technical categories and unweighted class imbalance, confirmed by our `6 x 6` confusion matrix where `Billing and Payments` hits `80.85%` F1).
3. **1:45–2:45 — Product Delivery (Parts 2–3 + Confusion Matrix UI)**: FastAPI REST endpoints (`/health`, `/api/tickets`, `/api/reports/*`), SQLite persistence, React workspaces (`Customer Submit`, `Manager Overview`, `All Tickets`, and our interactive `Model Performance` dashboard).
4. **2:45–3:45 — Engineering Reliability (Parts 4–6)**: Pytest mock isolation (`353e09b`), GitHub Actions `backend-ci`, `frontend-ci`, `docker-build-push` (`model-v1.0.0`), Docker containers, GHCR images, Render Free hosting + ephemeral SQLite caveat.
5. **3:45–5:00 — Observability & Governance (Parts 7–8 + MLflow Cloud)**: Evidently AI `0.7.23` daily cron (`30 2 * * *`), read-only MLflow gateway security (`403` fail-closed proxy), source attribution, and honest production readiness roadmap.

---

## 2. Part-Wise Summary (Parts 1 to 8)

- **Part 1 (ML Pipeline)**: Prepared `21,283` tickets, trained TF-IDF + Logistic Regression & PyTorch FastText, logged to MLflow Drive DB, versioned outputs in Drive DVC.
- **Part 2 (FastAPI Backend)**: Built REST inference service loading `model.pt`, `featurizer.json`, `config.json`; enforced `0.60` `Manual Review` rule and stored tickets in SQLite.
- **Part 3 (React Frontend)**: Connected React UI (`SubmitTicket`, `ManagerDashboard`, `AllTickets`) to FastAPI using `VITE_API_BASE_URL` and Vite proxy for Colab testing.
- **Part 4 (Automated Testing)**: Fixed `TestClient` lifespan fixture (`monkeypatch.setattr("app.main.TicketPredictor", MockPredictor)`) and achieved `11 passed` across unit + API integration tests.
- **Part 5 (GitHub Actions CI/CD)**: Verified `backend-ci` (Python 3.11) and `frontend-ci` (Node 22 + oxlint + Vite), normalized lowercase GHCR tag (`${GITHUB_REPOSITORY,,}`).
- **Part 6 (Docker & Render Deployment)**: Built `ticketrouter-api:v1.0.0` locally, published public GHCR image, deployed backend & frontend cleanly on Render Free tier.
- **Part 7 (Evidently Monitoring)**: Fixed `queue` column schema (`DataDefinition`) in `src/monitor.py`, generated JSON/HTML drift reports, verified daily `cron: "30 2 * * *"` (`08:00 AM IST`).
- **Part 8 & Enhancements**: Verified all 12 manual checklist items, released `model-v1.0.0` cleanly with `CC-BY-NC-4.0` attribution, added interactive `Model Performance` confusion matrix UI, deployed read-only MLflow cloud service, and organized submission folders.

---

## 3. 34 Viva Questions & Simple Answers

1. **What is TicketRouter?**  
   An AI-powered support-ticket routing web application that classifies customer complaints into six support queues, scores confidence, sends low-confidence tickets to manual review, and runs a full MLOps lifecycle.
2. **What problem does it solve?**  
   Manual ticket triage at support desks is slow and inconsistent; TicketRouter automates queue assignment with confidence gating in under a millisecond on CPU.
3. **What is FDE (Forward Deployed Engineering)?**  
   FDE focuses on solving the real end-user workflow in its actual environment (API, UI, manual review fallback, monitoring, and deployment limitations), not just offline model training.
4. **What is MLOps?**  
   MLOps is the engineering practice of automating and tracking data/model versioning, experiment logging, testing, CI/CD packaging, cloud deployment, and drift monitoring reliably.
5. **What is DVC (Data Version Control)?**  
   DVC is a version-control tool alongside Git that stores large datasets and model weights in remote storage (like Google Drive) while Git tracks small `.dvc`/`dvc.lock` hash pointer files.
6. **What is a DVC pipeline (`dvc.yaml`)?**  
   A reproducible multi-stage graph (`prepare` -> `baseline` and `prepare` -> `train`) where DVC tracks code, parameters, data dependencies, outputs, and metrics hashes (`dvc.lock`).
7. **What is MLflow?**  
   MLflow is an experiment-tracking platform that logs run IDs, hyperparameters, per-epoch metrics, durations, and model metadata so runs can be reproduced and compared visually.
8. **What is TF-IDF?**  
   Term Frequency–Inverse Document Frequency converts text into sparse numeric weights by boosting words/bigrams frequent in one ticket yet rare across all tickets.
9. **What is Logistic Regression?**  
   A fast linear classifier that learns per-feature weights for each class and applies softmax/probabilities to predict categories; used here with TF-IDF (`1–2` n-grams) as our baseline.
10. **What is FastText (and how did we build it in PyTorch)?**  
    A lightweight neural text classifier using `nn.EmbeddingBag(mode="mean")` that averages word and hashed-bigram embeddings per ticket into a 50-D vector, then applies a linear layer (`nn.Linear`) to output 6 queue logits.
11. **What is tokenization?**  
    Splitting raw lowercase text into normalized word/number tokens using regex `[a-z0-9]+`.
12. **What is a bigram?**  
    A sequence of two consecutive tokens (e.g., `"charged twice"`), capturing short word-order phrases without deep transformers.
13. **What is an embedding?**  
    A dense learned numeric vector (size `50` in our model) representing words or hashed bigram buckets in semantic space.
14. **Why do we hash bigrams into 200,000 buckets (`zlib.crc32`)?**  
    Word pairs grow huge in memory; deterministic CRC32 hashing (`stable_hash % 200000`) bounds embedding table memory cleanly while staying deterministic across Python restarts (unlike Python's salted `hash()`).
15. **What is an epoch?**  
    One complete training pass over all `13,620` training-split tickets (`10` epochs configured in `params.yaml`).
16. **What is accuracy?**  
    The fraction of all predictions that match the true label (`(TP+TN)/Total` across all classes; `2,352 / 4,257 = 55.25%` for FastText).
17. **What is macro F1-score?**  
    The unweighted average of the F1-score (`2*P*R / (P+R)`) computed separately for each of the 6 queues, giving equal importance to smaller queues like `Returns and Exchanges`.
18. **Why did we use six support queues?**  
    The dataset (`Tobi-Bueck/customer-support-tickets`) is filtered to English records across the six operational teams: `Billing and Payments`, `Customer Service`, `IT Support`, `Product Support`, `Returns and Exchanges`, and `Technical Support`.
19. **Why is the confidence threshold `0.60`?**  
    It acts as an FDE safety guardrail: predictions with confidence `>= 0.60` route automatically (`68.57%` held-out accuracy), while uncertain predictions `< 0.60` go to `Manual Review` rather than misrouting customers (`38.87%` raw accuracy).
20. **What is FastAPI?**  
    A modern Python web framework built on Starlette and Pydantic offering automatic request validation, async lifespan model loading, and built-in Swagger/OpenAPI docs (`/docs`).
21. **What is SQLite?**  
    A lightweight file-based relational SQL database (`ticketrouter.db` for tickets and `mlflow.db` for tracking) requiring zero external DB servers.
22. **What is React (with Vite)?**  
    React builds component-based interactive UIs (`SubmitTicket`, `ManagerDashboard`, `AllTickets`, `ModelPerformance`), bundled rapidly for dev and production static hosting by Vite.
23. **What is Pytest?**  
    Python's automated testing framework used to run our 5 feature/model unit tests (`tests/test_features_model.py`), 6 FastAPI integration tests (`tests/test_api.py`), and evaluation/gateway security checks.
24. **Why do API tests use `MockPredictor` and `monkeypatch.setattr`?**  
    Clean CI runners do not store gitignored `models/*.pt` binaries; patching `app.main.TicketPredictor` before entering `TestClient(app)` keeps `lifespan` startup working with a temporary `tmp_path` SQLite DB.
25. **What is CI/CD?**  
    Continuous Integration automatically validates code, tests, lint, and builds on every push/PR; Continuous Delivery automates packaging and image publishing cleanly.
26. **What is GitHub Actions?**  
    GitHub's automation runner executing `.github/workflows/ci.yml` (validation & Docker publish) and `.github/workflows/monitor.yml` (daily drift checks).
27. **What is Docker?**  
    Containerization packaging code, dependencies, and runtime environment (`python:3.11-slim` + CPU torch + `models/`) into a portable image that behaves identically on laptops and Render.
28. **What is GHCR (GitHub Container Registry)?**  
    GitHub's OCI Docker registry (`ghcr.io/ysirishchandra-lgtm/...`) storing versioned images deployed by Render (`ticketrouter:v1.0.0` and `ticketrouter-mlflow:v1.0.0`).
29. **What is Render (and its Free tier limitation)?**  
    Cloud hosting platform serving our Docker backend (`ticketrouter-api`), static React site (`ticketrouter-frontend`), and read-only MLflow service. Its Free tier sleeps after 15 min inactivity (causing ~30–60s cold starts) and uses ephemeral container storage that resets SQLite unless seeded at boot or migrated to managed PostgreSQL.
30. **What is Evidently AI and what is data drift?**  
    Evidently is an ML observability library comparing live production feature distributions (`text_length`, `word_count`, `queue`) against `17,026` training baseline rows using Wasserstein and Jensen-Shannon distances. Data drift signals distribution shift, **not** proven accuracy drop (which needs ground-truth labels).
31. **What are our actual model results?**  
    TF-IDF Baseline reached `55.86%` test accuracy and `49.57%` macro-F1; PyTorch FastText reached `54.37%` val accuracy / `52.72%` val macro-F1 (`epoch 10`) and **`55.25%` held-out test accuracy / `53.31%` held-out macro-F1**.
32. **Why is our model accuracy around 55%?**  
    Real customer complaints overlap heavily between `Technical Support` (`5,486` training samples), `Product Support` (`3,543`), and `IT Support` (`2,266`), plus `class_weighting: false` biases ambiguous tickets toward `Technical Support`. Conversely, distinct vocabulary makes `Billing and Payments` achieve `80.85%` F1.
33. **What genuine technical challenges did we solve?**  
    (a) `TestClient` `lifespan` crash when `models/` is missing (`353e09b`), (b) GHCR uppercase repo rejection (`d71de02`), (c) Evidently `0.7.23` `ValueError: got 1 class` solved with `DataDefinition` (`baa3cca`), (d) Render `Free` + Private GHCR image resolution, (e) Read-only MLflow `3.19.0` fail-closed proxy gateway, and (f) GHCR `write_package` Actions access & `model-v1.0.0` release integration.
34. **What improvements would make this production-ready?**  
    Replace SQLite with managed PostgreSQL, add agent feedback/correction logging to compute live accuracy, enable `class_weighting: true` or fine-tune a small transformer encoder (`DistilBERT`/LoRA) to separate `Technical` vs `Product` vs `IT` queues, and store production telemetry/artifacts on durable object storage.
