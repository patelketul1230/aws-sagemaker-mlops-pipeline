import hashlib
import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)

class SageMakerModelRegistry:
    """
    SageMaker Model Registry Governance & Cryptographic Model Signing.
    """
    def __init__(self, package_group_name: str = "enterprise-bedrock-models"):
        self.package_group_name = package_group_name
        self.registry: List[Dict[str, Any]] = []

        # Pre-seed registry with model versions
        self._seed_default_registry()

    def _seed_default_registry(self):
        default_models = [
            {
                "model_version": 1,
                "custom_model_name": "llama3-8b-instruct-base",
                "model_arn": "arn:aws:sagemaker:us-east-1:302524630010:model-package/enterprise-bedrock-models/1",
                "approval_status": "APPROVED",
                "accuracy": 0.912,
                "signature": "sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
            },
            {
                "model_version": 2,
                "custom_model_name": "llama3-8b-custom-finetuned",
                "model_arn": "arn:aws:sagemaker:us-east-1:302524630010:model-package/enterprise-bedrock-models/2",
                "approval_status": "PENDING_MANUAL_APPROVAL",
                "accuracy": 0.934,
                "signature": "sha256:88d4266fd4e6338d13b845fcf289579d209c897823b9217da3e161936f031589"
            }
        ]
        for m in default_models:
            self.registry.append(m)

    def register_model_package(self, model_version: int, accuracy: float, artifact_uri: str, custom_model_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Registers model version and generates cryptographic SHA-256 signature.
        """
        sig_input = f"{self.package_group_name}-v{model_version}-{accuracy}-{artifact_uri}"
        signature = f"sha256:{hashlib.sha256(sig_input.encode()).hexdigest()}"

        record = {
            "model_version": model_version,
            "custom_model_name": custom_model_name or f"custom-model-v{model_version}",
            "model_arn": f"arn:aws:sagemaker:us-east-1:302524630010:model-package/{self.package_group_name}/{model_version}",
            "approval_status": "PENDING_MANUAL_APPROVAL",
            "accuracy": accuracy,
            "signature": signature
        }
        self.registry.append(record)
        logger.info(f"Registered model version {model_version} in SageMaker Model Registry.")
        return record

    def update_approval_status(self, model_version: int, new_status: str) -> Dict[str, Any]:
        """
        Updates model approval status (APPROVED, REJECTED).
        """
        if new_status not in ["APPROVED", "REJECTED", "PENDING_MANUAL_APPROVAL"]:
            raise ValueError("Status must be APPROVED, REJECTED, or PENDING_MANUAL_APPROVAL.")

        for m in self.registry:
            if m["model_version"] == model_version:
                m["approval_status"] = new_status
                return {"status": "SUCCESS", "model_version": model_version, "approval_status": new_status}

        return {"status": "ERROR", "message": f"Model version {model_version} not found."}

    def list_registered_models(self) -> List[Dict[str, Any]]:
        return self.registry
