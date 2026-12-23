# DVC Pipeline & Data Preparation Records

This folder mirrors the verified root DVC configuration files (`dvc.yaml`, `dvc.lock`, `params.yaml`) for submission clarity while preserving root operational paths for `dvc repro` / `dvc pull`.

- **Remote**: `/content/drive/MyDrive/ticketrouter-dvc` (Google Drive)
- **Data Manifest (`data/prepared`)**: `files/md5/9a/c91afaa48633cbe793ba4bc24f61ed.dir`
  - `train.csv`: `17,026` records (`Technical Support`: `5,486`, `Product Support`: `3,543`, `Customer Service`: `2,856`, `IT Support`: `2,266`, `Billing and Payments`: `1,936`, `Returns and Exchanges`: `939`)
  - `test.csv`: `4,257` records (`Technical Support`: `1,372`, `Product Support`: `886`, `Customer Service`: `714`, `IT Support`: `567`, `Billing and Payments`: `484`, `Returns and Exchanges`: `234`)
  - **Total Prepared Dataset**: `21,283` deduplicated English customer support tickets across `6` queues (`80/20` stratified split, `seed=42`).
- **Model Manifest (`models/`)**: `files/md5/8c/ef1d232fe38ac7feb5b04fe1165712.dir` (`config.json`, `featurizer.json`, `model.pt`, `weights.npz`).
