# TicketRouter — Part 6 Deployment & Verification Results

**Verification Date**: 2026-12-23  
**Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  

---

## 1. Local Model & Docker Desktop Verification (Step 27.1–27.4)

- **Docker Engine**: `29.10.2` (`desktop-linux` context, LinuxKit `7.0.14`, Docker Compose `v5.8.1`; `wsl --status`: WSL not installed).
- **Recovered Archive**: `C:\Users\User\Downloads\ticketrouter-model-v1.zip` (`37,842,028` bytes, SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`).
- **Extracted Model Checksums (`models/`)**:
  - `config.json`: `407` bytes, MD5 `5D861D08ADE2C61116E4D99BFEDB222E` (`mlflow_run_id: 5d633ed9f5aa41cf964dc39866490364`, `best_epoch: 10`, `best_val_macro_f1: 0.5271659133906895`)
  - `model.pt`: `40,890,895` bytes, MD5 `970E51E73D249538F02070845DC555B6`
  - `featurizer.json`: `77,133` bytes, MD5 `48542A46B20782647C08EEA007C2A56D`
- **Local Docker Image**: `ticketrouter-api:v1.0.0`, Image ID `18d666a160a2` (`390MB` content size, `1.72GB` disk usage).
- **Local Running Container**: `ticketrouter-api` (`2c182eae26a1`, `127.0.0.1:8000->8000/tcp`).
- **Local Endpoint Checks (`http://localhost:8000`)**:
  - `GET /health` -> HTTP `200`: `{"status":"healthy","service":"TicketRouter","model_loaded":true}`
  - `GET /docs` -> HTTP `200`: `TicketRouter API 1.0.0 OAS 3.1` ([evidence/part6_local_docker_docs.png](../../screenshots/backend/part6_local_docker_docs.png))
  - `POST /api/tickets` -> HTTP `201`: `TKT-000001` (`Docker Smoke User`), `predicted_queue: "Billing and Payments"`, `confidence: 1.0`, `assigned_queue: "Billing and Payments"`, `needs_review: false`, `model_version: "5d633ed9f5aa41cf964dc39866490364"`, `inference_latency_ms: 42.255`.
  - `GET /api/tickets/1` & `GET /api/reports/summary` verified `total_tickets: 1`, `open_tickets: 1`, `needs_review: 0`.

---

## 2. GHCR Publishing & GitHub Actions Status (Step 27.5)

- **Published Public GHCR Image**:
  - `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` -> digest `sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`, size `856`
  - `ghcr.io/ysirishchandra-lgtm/ticketrouter:latest` -> digest `sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`, size `856`
  - Anonymous pull check (`ghcr.io` token + manifest GET): **HTTP `200`** after setting GHCR package visibility to **Public** (verified in PowerShell and Colab Cell 2).
- **Pending Automated CI Blocker (Recorded Accurately)**:
  - GitHub Releases (`ysirishchandra-lgtm/TicketRouter`): `HTTP 200 | Count=0` (`model-v1.0.0` release not yet published).
  - Run `51349380518` (`9b10693`, `TicketRouter_Part6.ipynb` draft push):
    - `Frontend validation` (`158640743842`): **`success`**
    - `Backend validation` (`158640744310`): **`success`**
    - `Build and publish Docker image` (`158641219477`): **`failure`** *(fails at `Download production model release` awaiting `model-v1.0.0`)*
  - Previous Run `51310253630` (`3c7bfc1`): identical split (`Backend` + `Frontend` = **`success`**, `Build and publish Docker image` = **`failure`**).

---

## 3. Render Hosted Services (Steps 28–29)

### Backend Web Service (`ticketrouter-api`)
- **Dashboard URL**: `https://dashboard.render.com/web/srv-dclt0rm1egvs73d6d50g`
- **Public URL**: `https://ticketrouter-api-i13s.onrender.com`
- **Configuration**: `Existing Image` (`ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`, digest `sha256:453f67d8285e47d470f46bfd5d92854b0fc507e95306233b6a50b517af2525d5`), `No credential`, Region `Oregon (US West)`, **`Free` (`$0 / month`, `0.1 CPU`, `512 MB RAM`)**, `PORT=10000`, `TICKETROUTER_CORS_ORIGINS=https://ticketrouter-frontend-saj6.onrender.com`.
- **Deploys**: Initial `dep-dclt0s61egvs73d6d5ug` (`44.6s`, `Live`); CORS redeploy `dep-dclt2mdbedkc738ob0g0` (`32.4s`, `Live`).
- **Verified Endpoints**:
  - `GET /health` -> HTTP `200`: `{"status":"healthy","service":"TicketRouter","model_loaded":true}`
  - `GET /docs` -> HTTP `200`: `TicketRouter API 1.0.0 OAS 3.1`
  - `GET /openapi.json` -> Paths: `/api/reports/queues, /api/reports/summary, /api/tickets, /api/tickets/{ticket_id}, /health`
  - `OPTIONS /api/tickets` (`Origin: https://ticketrouter-frontend-saj6.onrender.com`) -> HTTP `200`, `access-control-allow-origin: https://ticketrouter-frontend-saj6.onrender.com`

### Frontend Static Site (`ticketrouter-frontend`)
- **Dashboard URL**: `https://dashboard.render.com/static/srv-dclt22vlot8c738fvq9g`
- **Public URL**: `https://ticketrouter-frontend-saj6.onrender.com`
- **Configuration**: **`Free` (`$0 / month`)**, Repo `ysirishchandra-lgtm/TicketRouter`, Branch `main`, Root `frontend`, Build `npm ci && npm run build`, Publish `dist`, Env `VITE_API_BASE_URL=https://ticketrouter-api-i13s.onrender.com`.
- **Deploy**: `dep-dclt237lot8c738fvqug` (`14.7s`, `Live`).

---

## 4. End-to-End Synthetic Verification & Persisted Records

| Ticket | Origin | Customer | Predicted Queue | Confidence | Assigned Queue | Needs Review | Model Version | Latency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TKT-000001` | Hosted Frontend (`https://ticketrouter-frontend-saj6.onrender.com`) | `Render E2E Student` | `Billing and Payments` | `1.0` (`100.0%`) | `Billing and Payments` | `false` | `5d633ed9f5aa41cf964dc39866490364` | `1.582 ms` |
| `TKT-000002` | Google Colab (`TicketRouter_Part6.ipynb`) | `Colab Endpoint Verifier` | `IT Support` | `0.9591` | `IT Support` | `false` | `5d633ed9f5aa41cf964dc39866490364` | `62.384 ms` |

- **Manager Dashboard & All Tickets**: Verified live counts (`1` after browser submit, `2` after Colab verification via `GET /api/reports/summary` & `GET /api/reports/queues`), browser reload persistence on `All Tickets`, and matching record in deployed Swagger `/docs` (`0` console errors, `0` CORS errors).
- **Colab Verification Notebook ([TicketRouter_Part6.ipynb](../../notebooks/06_Deployment/TicketRouter_Part6.ipynb))**: Cell 2 (`[5]`) verbatim output saved inside `.ipynb`; all 4 cells executed cleanly in the Colab runtime (`TKT-000002` confirmed on deployed backend), while independent PowerShell + browser checks directly captured `/health`, `/docs`, `/openapi.json`, `/api/reports/*`, hosted frontend HTTP `200`, and `CORS` headers because Colab isolates stdout inside cross-site iframes.

---

## 5. Screenshot Evidence Index

- [part6_local_docker_docs.png](../../screenshots/backend/part6_local_docker_docs.png) — Local Docker container Swagger `/docs` (`http://localhost:8000/docs`)
- [part6_render_backend.png](../../screenshots/deployment/part6_render_backend.png) — Render Web Service `ticketrouter-api` (`Free`, `Live`, `https://ticketrouter-api-i13s.onrender.com`)
- [part6_render_health.png](../../screenshots/backend/part6_render_health.png) — Deployed `/health` HTTP `200` JSON response
- [part6_render_docs.png](../../screenshots/backend/part6_render_docs.png) — Deployed Swagger UI (`/docs`)
- [part6_render_frontend.png](../../screenshots/deployment/part6_render_frontend.png) — Render Static Site `ticketrouter-frontend` (`Live`, `https://ticketrouter-frontend-saj6.onrender.com`)
- [part6_hosted_ticket_submit.png](../../screenshots/frontend/part6_hosted_ticket_submit.png) — Hosted frontend synthetic submission `TKT-000001` (`Billing and Payments`, `100.0%`)
- [part6_hosted_manager_dashboard.png](../../screenshots/frontend/part6_hosted_manager_dashboard.png) — Hosted Manager Dashboard live metrics
- [part6_hosted_all_tickets.png](../../screenshots/frontend/part6_hosted_all_tickets.png) — Hosted All Tickets table showing `TKT-000001` after page reload
