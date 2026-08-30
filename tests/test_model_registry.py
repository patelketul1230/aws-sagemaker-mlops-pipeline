import pytest
from src.mlops.model_registry import SageMakerModelRegistry

def test_model_registration_and_signature():
    registry = SageMakerModelRegistry()
    record = registry.register_model_package(model_version=3, accuracy=0.945, artifact_uri="s3://models/v3.tar.gz")
    assert record["model_version"] == 3
    assert record["approval_status"] == "PENDING_MANUAL_APPROVAL"
    assert record["signature"].startswith("sha256:")

def test_update_approval_status():
    registry = SageMakerModelRegistry()
    res = registry.update_approval_status(model_version=1, new_status="APPROVED")
    assert res["status"] == "SUCCESS"
    assert res["approval_status"] == "APPROVED"
