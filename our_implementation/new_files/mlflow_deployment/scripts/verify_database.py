import argparse
import hashlib
import os
import shutil
import sqlite3
import sys
from pathlib import Path

EXPECTED_SEED_SHA256 = "849a9d3e3c3a9e260d0031600361bee994db0b64cb695d1556500fe05c2ca854"
EXPECTED_EXPERIMENT = "ticket-router"
EXPECTED_RUN_IDS = {
    "5d633ed9f5aa41cf964dc39866490364",
    "284fc18f63114da29c0e720844d46f8c",
    "78b364eca5a3452091306c97af46f9ef",
    "24f9559aea0841bcb08c770274516fab",
    "4fb600cec939489986b9e955cae59f0d",
    "8ad0cc115a154e72ac0d12c7ec09a649",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_sqlite_contents(db_path: Path) -> None:
    uri = db_path.resolve().as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as conn:
        integrity = conn.execute("PRAGMA integrity_check").fetchall()
        if integrity != [("ok",)]:
            raise RuntimeError(f"SQLite integrity check failed: {integrity}")

        exps = {
            row[1]: row[0]
            for row in conn.execute("SELECT experiment_id, name FROM experiments").fetchall()
        }
        if EXPECTED_EXPERIMENT not in exps:
            raise RuntimeError(f"Missing experiment '{EXPECTED_EXPERIMENT}'; found {list(exps.keys())}")

        runs = conn.execute(
            "SELECT run_uuid, status FROM runs WHERE experiment_id = ?",
            (exps[EXPECTED_EXPERIMENT],),
        ).fetchall()
        found_ids = {r[0] for r in runs}
        if found_ids != EXPECTED_RUN_IDS:
            raise RuntimeError(
                f"Run inventory mismatch. Missing={EXPECTED_RUN_IDS - found_ids}, Extra={found_ids - EXPECTED_RUN_IDS}"
            )
        non_finished = [r for r in runs if r[1] != "FINISHED"]
        if non_finished:
            raise RuntimeError(f"Unexpected run statuses: {non_finished}")

        metric_rows = conn.execute("SELECT COUNT(*) FROM metrics").fetchone()[0]
        if metric_rows <= 0:
            raise RuntimeError("No historical metric rows found.")


def prepare_runtime_db(seed_path: Path, runtime_path: Path) -> str:
    if not seed_path.is_file():
        raise FileNotFoundError(f"Seed database missing: {seed_path}")

    actual_sha = sha256_file(seed_path)
    if actual_sha != EXPECTED_SEED_SHA256:
        raise RuntimeError(f"Seed checksum mismatch: {actual_sha} != {EXPECTED_SEED_SHA256}")

    verify_sqlite_contents(seed_path)

    runtime_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_copy = runtime_path.with_suffix(".db.tmp")
    shutil.copy2(seed_path, tmp_copy)
    os.replace(tmp_copy, runtime_path)
    verify_sqlite_contents(runtime_path)
    return actual_sha


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify immutable MLflow seed DB and stage runtime copy.")
    parser.add_argument(
        "--seed",
        default=os.getenv("MLFLOW_SEED_DB", "/app/seed/mlflow-deployment.db"),
    )
    parser.add_argument(
        "--runtime",
        default=os.getenv("MLFLOW_RUNTIME_DB", "/tmp/mlflow-runtime.db"),
    )
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()

    seed_path = Path(args.seed)
    if args.verify_only:
        actual = sha256_file(seed_path)
        if actual != EXPECTED_SEED_SHA256:
            raise RuntimeError(f"Seed checksum mismatch: {actual} != {EXPECTED_SEED_SHA256}")
        verify_sqlite_contents(seed_path)
        print(f"[PASS] Seed verified cleanly: {seed_path} (sha256={actual}, 6 FINISHED runs)")
        return 0

    runtime_path = Path(args.runtime)
    actual = prepare_runtime_db(seed_path, runtime_path)
    print(f"[PASS] Seed SHA-256 verified ({actual}) -> staged runtime DB: {runtime_path} (6 FINISHED runs)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        raise SystemExit(1)
