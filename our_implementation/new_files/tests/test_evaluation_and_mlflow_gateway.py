import json
import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]


def test_confusion_matrix_json_integrity():
    cm_path = ROOT / "experiment_results" / "model_evaluation" / "fasttext_confusion_matrix.json"
    assert cm_path.is_file()
    data = json.loads(cm_path.read_text(encoding="utf-8"))

    matrix = data["matrix"]
    norm = data["normalized_matrix"]
    labels = data["labels"]

    assert len(labels) == 6
    assert len(matrix) == 6
    assert all(len(row) == 6 for row in matrix)
    assert sum(sum(row) for row in matrix) == 4257

    diag = sum(matrix[i][i] for i in range(6))
    assert diag == data["overall"]["correct_predictions"] == 2352
    assert 4257 - diag == data["overall"]["incorrect_predictions"] == 1905
    assert abs(data["overall"]["accuracy"] - (diag / 4257)) < 1e-12
    assert abs(data["overall"]["accuracy"] - 0.5525017618040874) < 1e-9
    assert abs(data["overall"]["macro_f1"] - 0.5331219109404189) < 1e-9

    for i in range(6):
        assert sum(norm[i]) > 0.9999 and sum(norm[i]) < 1.0001
        assert sum(matrix[i]) == data["per_class"][i]["support"]


def test_model_comparison_json_integrity():
    cmp_path = ROOT / "experiment_results" / "model_evaluation" / "model_comparison.json"
    assert cmp_path.is_file()
    data = json.loads(cmp_path.read_text(encoding="utf-8"))
    by_id = {m["id"]: m for m in data["models"]}

    assert by_id["baseline"]["confusion_matrix_available"] is False
    assert abs(by_id["baseline"]["test_accuracy"] - 0.5586093493070238) < 1e-9
    assert by_id["fasttext"]["confusion_matrix_available"] is True
    assert abs(by_id["fasttext"]["test_macro_f1"] - 0.5331219109404189) < 1e-9


def test_mlflow_readonly_gateway_blocks_mutations():
    sys.path.insert(0, str(ROOT / "mlflow_deployment"))
    try:
        from readonly_gateway import app as gw_app
    finally:
        if str(ROOT / "mlflow_deployment") in sys.path:
            sys.path.remove(str(ROOT / "mlflow_deployment"))

    with TestClient(gw_app) as client:
        for path in [
            "/ajax-api/2.0/mlflow/experiments/create",
            "/ajax-api/2.0/mlflow/runs/create",
            "/ajax-api/2.0/mlflow/runs/delete",
            "/ajax-api/2.0/mlflow/runs/log-metric",
            "/ajax-api/2.0/mlflow/runs/set-tag",
            "/api/2.0/mlflow/registered-models/create",
        ]:
            resp = client.post(path, json={})
            assert resp.status_code == 403

        assert client.get("/get-artifact?path=../../etc/passwd").status_code == 403
        assert client.get("/ajax-api/2.0/mlflow/artifacts/list?run_id=1").status_code == 403
        assert client.delete("/api/2.0/mlflow/registered-models/delete").status_code == 403
        assert client.post("/graphql", json={"query": "mutation { deleteRun { ok } }"}).status_code == 403
