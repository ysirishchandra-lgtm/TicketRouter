# TicketRouter — CI/CD Workflow Architecture

Workflow definition: [.github/workflows/ci.yml](../../.github/workflows/ci.yml)  
Container build: [Dockerfile](../../Dockerfile)

---

## 1. Pipeline DAG

```text
push / pull_request (main)
   ├──► backend-ci (Python 3.11: pip serve+torch-cpu+pytest+httpx → compileall → pytest -v → app import)
   └──► frontend-ci (Node 22: npm ci → npm run lint → npm run build)
            │
            ▼  [needs: backend-ci & frontend-ci AND push to refs/heads/main]
     docker-build-push
       1. gh release download model-v1.0.0 (ticketrouter-model-v1.zip)
       2. unzip into models/ + verify config.json, model.pt, featurizer.json
       3. docker/setup-buildx-action@v3 + docker/login-action@v3 (ghcr.io)
       4. Normalize lowercase image name: ghcr.io/${GITHUB_REPOSITORY,,}
       5. Build & push :latest and :${{ github.sha }}
```

---

## 2. Security & Reliability Controls

- **Pull-Request Isolation**: `if: github.event_name == 'push' && github.ref == 'refs/heads/main'` prevents external pull requests from triggering `docker-build-push`.
- **Scoped Permissions**: `contents: read` + `packages: write` (minimal token permissions).
- **Concurrency Control**: `ticketrouter-ci-${{ github.ref }}` with `cancel-in-progress: true` stops superseded branch runs.
- **No Binary Commit Coupling**: `/models` stays gitignored; CI downloads `ticketrouter-model-v1.zip` from GitHub Release `model-v1.0.0` at container build time (pending Part 6 release publication).
