# Enterprise AWS Bedrock Fine-Tuning & SageMaker Hybrid MLOps Pipeline

Author: Ketul Patel | Principal Engineer and Cloud Architect  
Repository: `aws-sagemaker-mlops-pipeline`  
Live Web UI: `http://localhost:8080`  
AWS Services: AWS Bedrock (Model Customization, Model Evaluation Jobs), SageMaker Model Registry, AWS Lambda, API Gateway, CloudWatch Alarms, Terraform IaC

---

## Architecture Overview

The **Enterprise AWS Bedrock & SageMaker MLOps Pipeline** automates the entire machine learning lifecycle for foundation models—from dataset fine-tuning and safety evaluation to cryptographic model registry governance and zero-downtime canary endpoint deployments.

![AWS SageMaker MLOps Architecture](docs/assets/sagemaker_mlops_aws_architecture_diagram.png)

### Web UI Playground Visual Showcase

| Bedrock Model Fine-Tuning Job | Automated Model Evaluation & Quality Gate |
|---|---|
| ![Bedrock Fine-Tuning](docs/assets/mlops_bedrock_finetuning.png) | ![Model Evaluation](docs/assets/mlops_model_evaluation.png) |

| SageMaker Model Registry Governance | Zero-Downtime Canary Traffic Shift |
|---|---|
| ![Model Registry](docs/assets/mlops_model_registry.png) | ![Canary Deployment](docs/assets/mlops_canary_deployment.png) |

| Automated CloudWatch Alarm Rollback Simulation |
|---|
| ![Canary Rollback](docs/assets/mlops_canary_rollback.png) |

---

## Core Capabilities

1. **Bedrock Model Fine-Tuning (`create_model_customization_job`):** Customizes Meta Llama 3 8B and Titan models using S3 training datasets.
2. **Automated Bedrock Model Evaluation Jobs:** Calculates Toxicity (`<= 0.05`), Accuracy (`>= 0.85`), ROUGE-L, and BLEU scores with automated quality gates.
3. **SageMaker Model Registry Governance:** Manages model approval status (`APPROVED`, `PENDING_MANUAL_APPROVAL`, `REJECTED`) and cryptographic SHA-256 artifact signing.
4. **Zero-Downtime Canary Endpoint Deployments:** Executes gradual traffic shifting (10% -> 50% -> 100%) with automated CloudWatch alarm rollbacks.
5. **Interactive Web UI Playground:** Features 4 tabbed interface containers for testing fine-tuning, evaluation, registry governance, and canary deployments.

---

## Quick Start Guide

### 1. Prerequisites & Installation

```bash
git clone https://github.com/patelketul1230/aws-sagemaker-mlops-pipeline.git
cd aws-sagemaker-mlops-pipeline

# Create virtual environment and install dependencies
make install
```

### 2. Execute Automated Test Suite

```bash
make test
```

### 3. Deploy Infrastructure to AWS via Terraform

```bash
make deploy
```

Outputs:
- **API Gateway Endpoint:** Live HTTP endpoint URL
- **Model Package Group Name:** `enterprise-bedrock-models-dev`

### 4. Launch Interactive Web UI Playground

```bash
make ui
```
Open **`http://localhost:8080`** in your browser to test model fine-tuning, evaluation, registry governance, and canary traffic shifting visually!

### 5. Tear Down AWS Resources

```bash
make destroy
```

---

## Technical Documentation Links

- **[System Architecture & Sequence Flows](docs/architecture.md)**
- **[5 Ws + 1 H Architectural Breakdown](docs/5w_and_how.md)**
- **[Medium Sub-Blog 4.1: Building SageMaker & Bedrock Fine-Tuning Pipelines with Terraform](docs/blogs/blog_4_1_sagemaker_bedrock_finetuning_iac.md)**
- **[Medium Sub-Blog 4.2: Automated Model Evaluation Jobs for Toxicity and Accuracy](docs/blogs/blog_4_2_bedrock_model_evaluation_jobs.md)**
- **[Medium Sub-Blog 4.3: Model Registry Governance and Zero-Downtime Canary Deployments](docs/blogs/blog_4_3_model_registry_canary_deployments.md)**

---

## License & Enterprise Inquiries

This project is **Dual-Licensed**:

- **Open Source / Non-Commercial Use:** Licensed under the [GNU Affero General Public License v3.0 (AGPL-3.0)](LICENSE). Free for open-source projects, personal evaluation, and educational use.
- **Enterprise / Commercial Production Use:** Requires a paid **Enterprise Commercial License**. If your company intends to deploy or integrate this MLOps pipeline inside proprietary commercial applications, SaaS platforms, or private cloud infrastructure without open-sourcing the surrounding codebase, please contact the author for licensing terms.

**Licensing Requests & Inquiries:**
- **Author & Copyright Holder:** Ketul Patel
- **Licensing Request Email:** kpsub786@gmail.com
