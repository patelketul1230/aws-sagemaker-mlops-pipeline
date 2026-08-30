import os
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from mangum import Mangum

from src.mlops.bedrock_finetuning import BedrockFineTuningOrchestrator
from src.mlops.model_evaluator import BedrockModelEvaluator
from src.mlops.model_registry import SageMakerModelRegistry
from src.mlops.canary_deployment import CanaryDeploymentManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mlops_server")

app = FastAPI(
    title="AWS Bedrock & SageMaker MLOps Pipeline API",
    version="1.0.0",
    description="Production-grade API for Fine-Tuning, Model Evaluation, Model Registry, and Canary Deployments."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Instances
finetuning_orchestrator = BedrockFineTuningOrchestrator()
model_evaluator = BedrockModelEvaluator()
model_registry = SageMakerModelRegistry()
canary_manager = CanaryDeploymentManager()

# Request Models
class FineTuningRequest(BaseModel):
    job_name: str = Field(..., example="bedrock-llama3-custom-v1")
    custom_model_name: str = Field(..., example="llama3-8b-custom-finetuned")
    base_model_id: Optional[str] = Field("meta.llama3-8b-instruct-v1:0", example="meta.llama3-8b-instruct-v1:0")
    s3_train_uri: Optional[str] = Field("s3://aws-mlops-dataset-bucket/train.jsonl", example="s3://aws-mlops-dataset-bucket/train.jsonl")

class EvaluationRequest(BaseModel):
    model_id: str = Field(..., example="meta.llama3-8b-instruct-v1:0")
    task_type: Optional[str] = Field("TEXT_GENERATION", example="TEXT_GENERATION")

class ApprovalRequest(BaseModel):
    model_version: int = Field(..., example=2)
    approval_status: str = Field(..., example="APPROVED")

class CanaryDeploymentRequest(BaseModel):
    model_version: int = Field(..., example=2)
    simulate_alarm_trigger: Optional[bool] = Field(False, example=False)

@app.get("/health")
def health_check():
    return {
        "status": "HEALTHY",
        "service": "aws-sagemaker-mlops-pipeline",
        "registered_models_count": len(model_registry.list_registered_models())
    }

@app.post("/finetuning/create")
def create_finetuning_job(payload: FineTuningRequest):
    res = finetuning_orchestrator.create_fine_tuning_job(
        job_name=payload.job_name,
        custom_model_name=payload.custom_model_name,
        base_model_id=payload.base_model_id,
        s3_train_uri=payload.s3_train_uri
    )
    if res.get("status") == "ERROR":
        raise HTTPException(status_code=400, detail=res.get("message"))

    # Register newly fine-tuned model package in SageMaker Model Registry
    new_version = len(model_registry.list_registered_models()) + 1
    artifact_uri = res.get("custom_model_arn", f"s3://aws-mlops-dataset-bucket/models/{payload.custom_model_name}")
    reg_record = model_registry.register_model_package(
        model_version=new_version,
        accuracy=0.945,
        artifact_uri=artifact_uri,
        custom_model_name=payload.custom_model_name
    )
    res["registered_model_version"] = new_version
    res["model_registry_record"] = reg_record
    return res

@app.post("/model/evaluate")
def evaluate_model(payload: EvaluationRequest):
    return model_evaluator.run_model_evaluation_job(
        model_id=payload.model_id,
        task_type=payload.task_type
    )

@app.get("/registry/list")
def list_models():
    return {"models": model_registry.list_registered_models()}

@app.post("/registry/approve")
def approve_model(payload: ApprovalRequest):
    res = model_registry.update_approval_status(
        model_version=payload.model_version,
        new_status=payload.approval_status
    )
    if res.get("status") == "ERROR":
        raise HTTPException(status_code=404, detail=res.get("message"))
    return res

@app.post("/deployment/canary")
def canary_deploy(payload: CanaryDeploymentRequest):
    return canary_manager.execute_canary_traffic_shift(
        new_model_version=payload.model_version,
        simulate_alarm_trigger=payload.simulate_alarm_trigger
    )

handler = Mangum(app)
