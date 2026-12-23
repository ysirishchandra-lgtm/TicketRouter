# TicketRouter — Part 6 Deployment Guide (Steps 27–29)

This guide documents how Part 6 adapts Step 27 to **Docker Desktop on Windows**, publishes the container image containing our Part 1 trained FastText model to **GitHub Container Registry (GHCR)**, and deploys both services to **Render's Free tier** (Steps 28–29).

---

## 1. Execution Environment Architecture

| Component | Environment | Purpose |
| :--- | :--- | :--- |
| Model Recovery & Docker Build | Local Windows Laptop (`Docker Desktop 29.10.2`) | Extracts `models/` from `ticketrouter-model-v1.zip`, builds `ticketrouter-api:v1.0.0`, verifies `localhost:8000` |
| Container Registry | `ghcr.io/ysirishchandra-lgtm/ticketrouter` | Stores `:v1.0.0` and `:latest` (`Public` visibility for credential-free Render Free pull) |
| Backend API Hosting | Render Web Service (`Free`, `$0/mo`, `PORT=10000`) | Runs `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0` via **Existing Image** |
| Frontend Hosting | Render Static Site (`Free`, `$0/mo`) | Builds `frontend/` via `npm ci && npm run build`, publishes `dist/`, injects `VITE_API_BASE_URL` |
| Cloud HTTP Verification | Google Colab (`TicketRouter_Part6.ipynb`) | Independently verifies GHCR public manifest, `/health`, `/docs`, `/api/tickets`, frontend, and CORS headers |

---

## 2. Step 27 — Local Docker Desktop Build & GHCR Publication

1. **Verify Docker Engine**:
   ```powershell
   docker --version
   docker info
   docker compose version
   wsl --status
   ```
   *(On this host, `Docker Desktop 29.10.2` uses `desktop-linux` context with Linux containers.)*

2. **Extract Verified Part 1 Model into `models/`** (`/models` is gitignored in [.gitignore](../../.gitignore)):
   - Verified `ticketrouter-model-v1.zip` (`37,842,028` bytes, SHA-256 `3189deb0c8ad208617e12e4fc68706eff94935dc99febecc1dfc05c8145e5781`).
   - Extracted `config.json`, `model.pt`, and `featurizer.json` into `models/` and confirmed MD5 hashes match our Part 1 Drive DVC manifest `8c/ef1d232fe38ac7feb5b04fe1165712.dir`.

3. **Build & Run Locally** using the unmodified [Dockerfile](../../Dockerfile):
   ```powershell
   docker build -t ticketrouter-api:v1.0.0 .
   docker run -d --name ticketrouter-api -p 127.0.0.1:8000:8000 ticketrouter-api:v1.0.0
   ```
   The container runs `uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}`, loading `models/` once during FastAPI `lifespan` startup.

4. **Tag & Push to GHCR**:
   ```powershell
   docker tag ticketrouter-api:v1.0.0 ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0
   docker tag ticketrouter-api:v1.0.0 ghcr.io/ysirishchandra-lgtm/ticketrouter:latest
   # Authenticate securely via stdin (never commit tokens):
   # <PAT> | docker login ghcr.io -u ysirishchandra-lgtm --password-stdin
   docker push ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0
   docker push ghcr.io/ysirishchandra-lgtm/ticketrouter:latest
   ```
   Change package visibility on GitHub Packages to **Public** (educational non-commercial use under `Tobi-Bueck/customer-support-tickets` `CC-BY-NC-4.0`) so Render's Free **Existing Image** pulls without needing stored registry credentials.

---

## 3. Step 28 — Render Free Web Service (Backend)

1. In Render Dashboard (`+ New` -> **Web Service** -> **Existing Image**):
   - **Image URL**: `ghcr.io/ysirishchandra-lgtm/ticketrouter:v1.0.0`
   - **Credential**: `No credential`
   - **Name**: `ticketrouter-api`
   - **Region**: `Oregon (US West)`
   - **Compute**: **`Free` (`$0 / month`, `0.1 CPU`, `512 MB RAM`)**
2. Render injects `PORT=10000`, matching `CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]` in [Dockerfile](../../Dockerfile).
3. Verify `<BACKEND_URL>/health` returns HTTP `200` with `model_loaded: true` and `<BACKEND_URL>/docs` renders Swagger UI.

---

## 4. Step 29 — Render Free Static Site (Frontend) & CORS

1. In Render Dashboard (`+ New` -> **Static Site** -> Git Provider `ysirishchandra-lgtm/TicketRouter`):
   - **Name**: `ticketrouter-frontend`
   - **Branch**: `main`
   - **Root Directory**: `frontend`
   - **Build Command**: `npm ci && npm run build`
   - **Publish Directory**: `dist`
   - **Environment Variable**: `VITE_API_BASE_URL` = `https://ticketrouter-api-i13s.onrender.com` *(no trailing slash)*
2. In `ticketrouter-api` -> **Environment**, add:
   - `TICKETROUTER_CORS_ORIGINS` = `https://ticketrouter-frontend-saj6.onrender.com` *(no trailing slash)*
3. Save and verify backend redeploy reaches `Live`, then test end-to-end ticket creation, AI prediction, Manager Dashboard, All Tickets reload persistence, and Swagger `/docs`.

---

## 5. Lab Viva Quick-Reference Definitions

- **Existing Image Deployment vs Git Build on Render**: Because `models/` (`~41 MB`) is excluded from Git by `.gitignore`, building directly from Git without downloading a release would miss `models/config.json`; deploying the prebuilt GHCR image bundles `app/`, `src/`, and `models/` together cleanly.
- **`PORT` Environment Variable Substitution**: Render assigns a dynamic runtime port (`10000`); using shell form `CMD ["sh", "-c", "... --port ${PORT:-8000}"]` runs on `8000` locally and `10000` on Render without modifying source code.
- **Why Free-Tier SQLite Resets**: Free Render web services run on ephemeral container storage and spin down after ~15 minutes of inactivity; container restarts recreate `/app/ticketrouter.db` from a clean filesystem. (Managed PostgreSQL is deferred beyond Part 6.)
- **CORS (`TICKETROUTER_CORS_ORIGINS`)**: Because the React static site (`ticketrouter-frontend-saj6.onrender.com`) and FastAPI backend (`ticketrouter-api-i13s.onrender.com`) live on different origins, FastAPI's `CORSMiddleware` must explicitly allow the hosted frontend origin.
