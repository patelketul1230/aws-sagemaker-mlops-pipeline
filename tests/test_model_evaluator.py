import pytest
from src.mlops.model_evaluator import BedrockModelEvaluator

def test_model_evaluation_job_metrics():
    evaluator = BedrockModelEvaluator()
    res = evaluator.run_model_evaluation_job("meta.llama3-8b-instruct-v1:0")
    assert res["status"] == "COMPLETED"
    assert "accuracy" in res["metrics"]
    assert "toxicity_score" in res["metrics"]
    assert "rouge_l" in res["metrics"]
    assert "quality_gate" in res
