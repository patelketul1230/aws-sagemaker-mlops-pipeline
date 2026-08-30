# 5 Ws and How (5W1H) Architectural Analysis: Enterprise SageMaker & Bedrock MLOps Pipeline

Author: Ketul Patel | Principal Engineer and Cloud Architect

---

## 1. What
The **AWS SageMaker & Bedrock MLOps Pipeline** is an enterprise MLOps platform automating Bedrock custom model fine-tuning jobs, automated model evaluation (Toxicity, ROUGE, BLEU), SageMaker Model Registry governance, and zero-downtime canary endpoint deployments with automated alarm rollbacks.

---

## 2. Why
Fine-tuning foundation models without automated MLOps leads to governance risks, unsafe model releases, and service downtime. This platform provides:
- **Automated Model Fine-Tuning:** Customizes Llama 3 8B and Titan models using S3 datasets.
- **Objective Safety & Quality Gates:** Evaluates Toxicity (`<= 0.05`) and Accuracy (`>= 0.85`) before model approval.
- **Cryptographic Model Signing:** Signs every registered model package in SageMaker Model Registry with SHA-256.
- **Zero-Downtime Rollouts:** Canary traffic shifting (10% -> 50% -> 100%) with immediate CloudWatch alarm rollback.

---

## 3. Where
- **Cloud Infrastructure:** Provisioned in AWS (`us-east-1`) using 100% Terraform IaC.
- **Registry:** SageMaker Model Package Group (`enterprise-bedrock-models-dev`).
- **Models:** AWS Bedrock Custom Models (`meta.llama3-8b-instruct-v1:0` base).

---

## 4. When
- **Trigger:** On-demand or scheduled training data updates.
- **CI/CD Pipeline:** Model evaluation and registry approval gates block unverified models from reaching canary deployment.

---

## 5. Who
- **Target Audience:** MLOps Engineers, AI Architects, Data Scientists, and Cloud Solution Engineers building enterprise LLM pipelines on AWS.
- **Author & Copyright Holder:** Ketul Patel

---

## 6. How
- **Fine-Tuning:** `BedrockFineTuningOrchestrator` invokes `CreateModelCustomizationJob`.
- **Evaluation:** `BedrockModelEvaluator` calculates Toxicity, ROUGE-L, BLEU, and Accuracy.
- **Registry:** `SageMakerModelRegistry` updates approval status and issues SHA-256 signatures.
- **Canary Rollout:** `CanaryDeploymentManager` shifts traffic gradually and rolls back on CloudWatch alarm trigger.

---

## Visual Workflow Demonstrations

- **Fine-Tuning Playground:** `docs/assets/mlops_bedrock_finetuning.png`
- **Evaluation & Quality Gates:** `docs/assets/mlops_model_evaluation.png`
- **Model Registry Governance:** `docs/assets/mlops_model_registry.png`
- **Canary Traffic Shifting:** `docs/assets/mlops_canary_deployment.png`
- **Alarm Rollback Recovery:** `docs/assets/mlops_canary_rollback.png`

