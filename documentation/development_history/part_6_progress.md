# Part 6 Progress Tracker — Docker Desktop, GHCR & Hosted Render Deployment (Steps 27–29)

**Repository (`origin`)**: `https://github.com/ysirishchandra-lgtm/TicketRouter`  
**Local Workspace**: `C:\Users\User\Desktop\TicketRouter`  
**Execution Date**: 2026-12-23  
**Status**: **COMPLETED & VERIFIED** *(pending only optional GitHub Release `model-v1.0.0` upload for automated CI Docker publishing; manual Docker Desktop build & public GHCR push completed and deployed cleanly on Render Free tier)*

---

## Step-by-Step Checklist

| Step | Task | Environment | Status | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **Step 27.1** | Inspect Docker Desktop & WSL | Windows Laptop | **DONE** | Docker Engine `29.10.2` (`desktop-linux`), Compose `v5.8.1` (`wsl --status`: WSL not installed) |
| **Step 27.2** | Recover & extract Part 1 model archive | Windows Laptop | **DONE** | `ticketrouter-model-v1.zip` (`37,842,028` B, SHA-256 `3189deb0...`) extracted to `models/`; MD5s verified |
| **Step 27.3** | Build local Docker image (`Dockerfile` unmodified) | Docker Desktop | **DONE** | `ticketrouter-api:v1.0.0` (`18d666a160a2`, `390MB` content / `1.72GB` disk) |
| **Step 27.4** | Run local container & verify APIs | Docker Desktop + Browser | **DONE** | `ticketrouter-api` (`2c182eae26a1`), `/health` 200, `/docs` 200, `TKT-000001` (`Billing and Payments`, `1.0`) |
| **Step 27.5** | Push GHCR image & set Public visibility | Docker Desktop + GitHub | **DONE** | `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` & `:latest` (`sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`, anonymous HTTP `200`) |
| **CI Release Check** | Track GitHub Release `model-v1.0.0` & CI runs | GitHub Actions | **DOCUMENTED** | Runs `51310253630` & `51349380518`: `Backend` + `Frontend` **success**; `Build and publish Docker image` **failure** (`model-v1.0.0` release `Count=0`) |
| **Step 28** | Deploy free Render Web Service (`Existing Image`) | Render Free Tier | **DONE** | `https://ticketrouter-api-i13s.onrender.com` (`srv-dclt0rm1egvs73d6d50g`), `/health` 200 (`model_loaded: true`), `/docs` 200 |
| **Step 29** | Deploy free Render Static Site, configure CORS & E2E verify | Render Free Tier + Browser | **DONE** | `https://ticketrouter-frontend-saj6.onrender.com` (`srv-dclt22vlot8c738fvq9g`), `TICKETROUTER_CORS_ORIGINS` set, E2E `TKT-000001` & Colab `TKT-000002` verified |
| **Colab & Docs** | Execute `TicketRouter_Part6.ipynb`, save screenshots & docs | Colab + Local Git | **DONE** | [TicketRouter_Part6.ipynb](../../notebooks/06_Deployment/TicketRouter_Part6.ipynb), `8` Part 6 screenshots in `docs/evidence/`, docs updated |

---

## Live Hosted Endpoints (Preserved for Part 7)

- **Backend Web Service**: `https://ticketrouter-api-i13s.onrender.com` (`https://dashboard.render.com/web/srv-dclt0rm1egvs73d6d50g`)
- **Backend Health / Swagger**: `https://ticketrouter-api-i13s.onrender.com/health` · `https://ticketrouter-api-i13s.onrender.com/docs`
- **Frontend Static Site**: `https://ticketrouter-frontend-saj6.onrender.com` (`https://dashboard.render.com/static/srv-dclt22vlot8c738fvq9g`)
- **GHCR Public Image**: `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` (`sha256:18d666a160a27c471c00a115c631e4531107ef462a47fa7a7db8c8b3eed03d8c`)

---

## Known Limitations

- **Ephemeral SQLite Persistence on Render Free Tier**: SQLite (`ticketrouter.db`) lives in the container filesystem inside `ticketrouter-api`, so submitted tickets persist across browser page refreshes while the container remains running, but reset whenever the free service spins down, restarts, or redeploys.
- **Pending Automated CI Docker Job**: GitHub Actions `Build and publish Docker image` remains failed at `Download production model release` until `ticketrouter-model-v1.zip` is attached to GitHub Release `model-v1.0.0`.
- **Native Docker Desktop GUI Captures**: Docker Desktop CLI outputs (`docker images`, `docker ps`, `docker logs`) and browser Swagger UI ([docs/evidence/part6_local_docker_docs.png](../../screenshots/backend/part6_local_docker_docs.png)) were captured; native Windows Docker Desktop app tabs were not programmatically screenshotted without interrupting desktop focus.
