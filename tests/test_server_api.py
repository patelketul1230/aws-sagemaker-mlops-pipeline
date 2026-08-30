import pytest
from fastapi.testclient import TestClient
from src.server import app

client = TestClient(app)

def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "HEALTHY"

def test_finetuning_create_endpoint():
    payload = {"job_name": "test-api-job", "custom_model_name": "test-api-model"}
    res = client.post("/finetuning/create", json=payload)
    assert res.status_code == 200
    assert res.json()["job_name"] == "test-api-job"

def test_model_evaluate_endpoint():
    payload = {"model_id": "meta.llama3-8b-instruct-v1:0"}
    res = client.post("/model/evaluate", json=payload)
    assert res.status_code == 200
    assert "metrics" in res.json()

def test_registry_list_and_approve_endpoint():
    res = client.get("/registry/list")
    assert res.status_code == 200
    assert "models" in res.json()

    approve_payload = {"model_version": 1, "approval_status": "APPROVED"}
    res_approve = client.post("/registry/approve", json=approve_payload)
    assert res_approve.status_code == 200
    assert res_approve.json()["approval_status"] == "APPROVED"

def test_canary_deployment_endpoint():
    payload = {"model_version": 2, "simulate_alarm_trigger": False}
    res = client.post("/deployment/canary", json=payload)
    assert res.status_code == 200
    assert res.json()["status"] == "COMPLETED"
