# Original Instructor Source Reference (`3611628bc1ecdb41c980941c1015015a6ef9b8a7`)

- **Upstream Repository**: https://github.com/scott2srikanth1/ticketrouter.git
- **Pinned Base Commit SHA**: `3611628bc1ecdb41c980941c1015015a6ef9b8a7` (`Add HTTPX dependency for API integration tests`)
- **Total Files at Pinned Commit**: `72`

---

## Complete 72-File Blob & Size Manifest (`git ls-tree -r -l 3611628bc1ecdb41c980941c1015015a6ef9b8a7`)

| Path | Git Blob SHA | Size (Bytes) | Category |
| :--- | :--- | ---: | :--- |
| `.dvc/.gitignore` | `528f30c71c687de473bbb506c071e902beba6cd9` | 26 | DVC Config |
| `.dvc/config` | `1dd500f29070127ebf328f5947581fc6393a6a4c` | 99 | DVC Config |
| `.dvcignore` | `51973055237895f2d23e65e015793fd302f4b9da` | 139 | DVC Config |
| `.github/workflows/ci.yml` | `39fe78ad37e23cd3def4144d0e67b3723154814c` | 3,093 | CI/CD Workflow *(later patched)* |
| `.github/workflows/monitor.yml` | `8326a5aad31281eff125ea602be57fa57071e5ad` | 2,811 | Monitoring Workflow *(later patched)* |
| `.gitignore` | `f3e8315aea7eb1e24e95ebb3809899ff26ec7153` | 482 | Git Ignore Rules |
| `Dockerfile` | `56c56f4e9181d32998a1f5903bb292efce6aa610` | 599 | Serving Container |
| `TicketRouter_Recovery.ipynb` | `40a2c9e2710c80ee0f6603e0e726a848b3d82707` | 5,517 | Recovery Notebook |
| `app/__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | 0 | Backend API |
| `app/database.py` | `fd05b37a4a143b2aaf82af18666bd8d9cf2ee1b8` | 1,706 | Backend API |
| `app/main.py` | `04dc7e2c0b61c449060f5801b139a86b65a240c1` | 9,722 | Backend API |
| `app/predictor.py` | `ac25f68720f9e4bc4012f7b4e2daa25cdf034b3a` | 2,217 | Backend API |
| `config/runtime.yaml` | `4594d3865e1948a7174a32d0be33c38b8efab212` | 841 | Runtime Config |
| `data/label_review/it_support_review_batch_01.csv` | `fa9876c863d2578dadfce3d9a5d4e63b2ba128f0` | 57,845 | Label Review Sample |
| `data/label_review/it_support_review_batch_01_reviewed.csv` | `31256d428ca3d32609caa30cc1da7cc08c3fe2bb` | 61,945 | Label Review Sample |
| `data/label_review/it_support_review_batch_02.csv` | `2c393edb2e2a65d31c33c5fdaa33947ae18562e9` | 57,754 | Label Review Sample |
| `data/label_review/it_support_review_batch_02_reviewed.csv` | `954b9ca79170561baabf5c5d08afa310a27d83ef` | 61,854 | Label Review Sample |
| `data/label_review/it_support_review_batch_03.csv` | `0cc09d99c3aa091b1b9a7b64497f1f45d30d096b` | 61,419 | Label Review Sample |
| `data/label_review/it_support_review_batch_03_reviewed.csv` | `39d214ae51c8aa9fe9365221dc68dc0eb6abcede` | 65,519 | Label Review Sample |
| `data/label_review/ticket_label_review.csv` | `7b8c28981d53f44375a1c472099089d981c87a41` | 10,877,923 | Label Review Data |
| `data/sample_tickets.csv` | `c9d748c080666db8af697b451dc36aba5e99c7ac` | 83,207 | Synthetic Sample Data |
| `deploy/__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | 0 | Package Init |
| `docs/TICKETROUTER_RECOVERY.md` | `513010921daaa7933f4d12cd7e2c4e96dd058793` | 1,935 | Recovery Docs |
| `docs/brief.md` | `1ae8886a9fcbb3d9217000ac9b8c06a0d8acdbdc` | 579 | Customer Brief |
| `dvc.lock` | `e23dee7203332b33ba9a19e876306e2ef6cbc146` | 1,825 | DVC Lock Metadata |
| `dvc.yaml` | `09480fe6588c93c7b8dab017879afc46a0059a42` | 581 | DVC Pipeline |
| `frontend/.gitignore` | `a547bf36d8d11a4f89c59c144f24795749086dd1` | 253 | Frontend Config |
| `frontend/.oxlintrc.json` | `1255078235d0ce4e80ac34866d5ce2af89aa6220` | 231 | Frontend Lint |
| `frontend/README.md` | `d937833bd5b8c9cfc5978ab9f0fcfd68d4d8b42c` | 1,009 | Frontend Docs |
| `frontend/index.html` | `f94d687d35d7fa6e2c619c3f2c6b2ddea19bd219` | 360 | Frontend HTML |
| `frontend/index.html.1` | `cf305555384df53b4efc623dd301932ac6a16dd4` | 532,430 | Starter Snapshot |
| `frontend/index.html.2` | `86462e3ae370a3752626dc6184eccd79c1b461c7` | 532,274 | Starter Snapshot |
| `frontend/package-lock.json` | `369ed333ac558de9bb694c36108aea542cab3041` | 71,048 | Frontend Lockfile |
| `frontend/package.json` | `a008c8ee785b1430427537d0a0a598bda4a8fb25` | 575 | Frontend Deps |
| `frontend/public/favicon.svg` | `ab7b967bb8036e5b62a5a53e7ef44e33db0d6936` | 417 | Frontend Asset |
| `frontend/public/icons.svg` | `e9522193d9f796a9748e9ad8c952a5df73c87db9` | 5,031 | Frontend Asset |
| `frontend/src/App.css` | `dc9849cd42bc017fb8ac03065f028fbdef28e7d9` | 18,975 | Frontend Styles *(enhanced later)* |
| `frontend/src/App.jsx` | `0291189a9c45c56bf2e89b95d35213d52e5999bc` | 6,046 | Frontend Router *(enhanced later)* |
| `frontend/src/assets/hero.png` | `02251f4b956c55af2d76fd0788124d7eee2b45eb` | 13,057 | Frontend Asset |
| `frontend/src/assets/react.svg` | `6c87de9bb3358469122cc991d5cf578927246184` | 4,126 | Frontend Asset |
| `frontend/src/assets/vite.svg` | `5101b674df391399da71c767aa5c976426c9dc7a` | 8,709 | Frontend Asset |
| `frontend/src/index.css` | `6afd6847208b5545d29c9c7cdd2867d7cbb380bd` | 118 | Frontend CSS |
| `frontend/src/main.jsx` | `b9a1a6deac8775b5598874b2bc3c7971d82cf211` | 229 | Frontend Entry |
| `frontend/src/pages/AllTickets.jsx` | `d5d3be3d52908c09929aaee3fd46c8f29ed25fc1` | 7,810 | Frontend Page |
| `frontend/src/pages/ManagerDashboard.jsx` | `8273c31b23c9bf381efd5c877ee3e9e8b36b4d7d` | 9,385 | Frontend Page |
| `frontend/src/pages/SubmitTicket.jsx` | `be277836f15d3a053951ed35500c8aab027b00fd` | 5,132 | Frontend Page |
| `frontend/src/services/api.js` | `d32886f90f6338fabc32724c88f320024b7c386b` | 854 | Frontend API Client |
| `frontend/vite.config.js` | `d8419e3e69162be9bb4eeeaafcf55a7864e39de5` | 210 | Vite Config *(later patched)* |
| `metrics/baseline.json` | `0223979952a714b40a10d1b61f2e8d453c5343ee` | 110 | Reference Baseline Metrics |
| `metrics/fasttext.json` | `d2af57069a5a5a0e5007abee5bbd37501cfb249d` | 237 | Reference FastText Metrics |
| `metrics/fasttext_validation_v1.json` | `d2af57069a5a5a0e5007abee5bbd37501cfb249d` | 237 | Reference Validation Copy |
| `monitoring/__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | 0 | Package Init |
| `params.yaml` | `82fa872644cb709f33b80e550eae18a020e100b0` | 203 | Hyperparameters |
| `pyproject.toml` | `f268a1aa954e19c753106ad730c716687c8c627c` | 141 | Pytest & Ruff Config |
| `reference_monitoring.csv` | `c47019bc85fc46de518c55599c393946e4548948` | 478,359 | Evidently Reference Baseline |
| `requirements-monitor.txt` | `2b6e53fb363915cc2d31591b6244ef31d07e8a2d` | 89 | Monitoring Dependencies |
| `requirements-serve.txt` | `10ddd5705a8488c21dbd3f0767a3cf17048545e4` | 65 | Serving Dependencies |
| `requirements.txt` | `62e890f0f2f7d8a8cef8597605e66cf053dcbc50` | 165 | Training Dependencies |
| `scripts/bootstrap.py` | `865ba820f6b7973bd94b6eb2196b678891d20f55` | 7,063 | Colab Bootstrap Script |
| `scripts/make_sample.py` | `a8fd34d44195ce1df9820730bdeeced7109b7f2b` | 2,004 | Sample Data Generator |
| `scripts/preflight.py` | `554194b56c4992ddcd06e517f59469e6a3ca0f89` | 2,626 | Preflight Check Script |
| `src/__init__.py` | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | 0 | Package Init |
| `src/baseline.py` | `dcacbebca16142ee53c85e59c4385c8e80661ae1` | 1,568 | Baseline Training |
| `src/features.py` | `14b52e4b161c2cf09ad7a4c9d1751510daeccd10` | 2,188 | Text Featurizer |
| `src/hello.py` | `d6a4de320edc3dbcc7dbd9ab48b1d961fe21b4fc` | 418 | Hello Check |
| `src/model.py` | `685354b1bee6729c21ccb41ea5ac89bbd92f7f7e` | 1,221 | PyTorch FastText Model |
| `src/monitor.py` | `b516cbbcc9a0307f142084a0adf48a3514c0fb7e` | 4,065 | Evidently Monitor *(later patched)* |
| `src/prepare.py` | `c83b3cdfeaede18fe8cb1049b42c94b03df45bef` | 2,849 | Dataset Preparation |
| `src/tracking.py` | `0f73738cdf8e7b8516517146bd32e55c1d3496e0` | 270 | MLflow Config |
| `src/train.py` | `2c7a9afc2bc11ccde896999e4d2f09e0658af9e0` | 11,792 | FastText Training |
| `tests/test_api.py` | `a959972d7b1b6961b12c93edf86acf23d545aafa` | 3,373 | API Integration Tests *(later patched)* |
| `tests/test_features_model.py` | `61a108666b6ccce899441613188803d38743fa6c` | 1,092 | Unit Tests |
