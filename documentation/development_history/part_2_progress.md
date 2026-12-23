# TicketRouter — Part 2 Progress Tracker (FastAPI Model Serving)

Last Updated: 2026-12-23
Repository (`origin`): https://github.com/ysirishchandra-lgtm/TicketRouter
Execution Evidence: [TicketRouter_Part2.ipynb](../../notebooks/02_FastAPI/TicketRouter_Part2.ipynb) (executed in Colab and saved at commit `7fe873bc8f8649570672726465433f5631766ba6`)

---

## Summary Status

- **Part 2 Status**: **COMPLETED AND VERIFIED** (`4 / 4` steps: Steps 13–16)
- **Model Version Loaded**: `5d633ed9f5aa41cf964dc39866490364` (restored from Drive DVC manifest `/content/drive/MyDrive/ticketrouter-dvc/files/md5/8c/ef1d232fe38ac7feb5b04fe1165712.dir`)
- **Verified Artifacts**: `config.json` (`407` bytes), `model.pt` (`40,890,895` bytes), `featurizer.json` (`77,133` bytes), `weights.npz` (`40,889,592` bytes)

---

## Step-by-Step Verification

| Step | Task | Status | Verified Evidence |
| :--- | :--- | :--- | :--- |
| Phase 0 | Restore & verify Part 1 trained artifacts | `[x] VERIFIED` | Mounted `/content/drive`, restored 4 artifacts from `8c/ef1d232fe38ac7feb5b04fe1165712.dir`, verified 6 labels and `mlflow_run_id: 5d633ed9f5aa41cf964dc39866490364`. |
| Step 13 | Install serving & test dependencies | `[x] VERIFIED` | Verified `fastapi 0.168.1`, `uvicorn 0.58.0`, `pydantic 2.14.4`, `numpy 2.4.6`, `torch 2.14.1+cpu`, `httpx 0.29.0`, `pytest 9.2.0`, `requests 2.34.2`; `TicketRouter API` v1.0.0 imported cleanly. |
| Step 14 | Start FastAPI backend & verify `/health` | `[x] VERIFIED` | Uvicorn PID `2936` running on `0.0.0.0:8000`; `GET /health` returned HTTP `200` with `{'status': 'healthy', 'service': 'TicketRouter', 'model_loaded': True}`. |
| Step 15 | Inspect `/docs` & `/openapi.json`; test `POST /api/tickets` (all 6 queues) & SQLite | `[x] VERIFIED` | `/docs` HTTP `200` (`SwaggerUIBundle`), `/openapi.json` HTTP `200` (`5` paths); created `TKT-000001`–`TKT-000007` (HTTP `201`) and verified in `ticketrouter.db`. |
| Step 16 | Verify confidence-based routing (`CONFIDENCE_THRESHOLD = 0.60`) | `[x] VERIFIED` | Observed `5` auto-routed (`>= 0.60`) and `3` `Manual Review` (`< 0.60`) across `TKT-000001`–`TKT-000008`, plus controlled boundary verification (`0.5999` → `Manual Review`, `0.6000` → `Technical Support`). |
