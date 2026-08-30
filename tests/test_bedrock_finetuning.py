import pytest
from src.mlops.bedrock_finetuning import BedrockFineTuningOrchestrator

def test_create_fine_tuning_job_success():
    orchestrator = BedrockFineTuningOrchestrator()
    res = orchestrator.create_fine_tuning_job(
        job_name="test-ft-job-01",
        custom_model_name="test-custom-model-01"
    )
    assert res["status"] in ["COMPLETED", "IN_PROGRESS"]
    assert "job_arn" in res
    assert res["job_name"] == "test-ft-job-01"

def test_create_fine_tuning_job_missing_params():
    orchestrator = BedrockFineTuningOrchestrator()
    res = orchestrator.create_fine_tuning_job(job_name="", custom_model_name="")
    assert res["status"] == "ERROR"
