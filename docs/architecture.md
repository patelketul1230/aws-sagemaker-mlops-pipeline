# AWS Bedrock & SageMaker MLOps Pipeline Architecture Documentation

## System Topology & MLOps Workflow

The AWS SageMaker & Bedrock MLOps Pipeline automates fine-tuning, model evaluation, registry governance, and canary deployments.

![AWS SageMaker MLOps System Topology](assets/sagemaker_mlops_aws_architecture_diagram.png)

```mermaid
flowchart TD
    S3[S3 Training Dataset] -->|JSONL Ingestion| FineTune[AWS Bedrock Customization Job]
    FineTune -->|Output Model Package| Eval[Bedrock Automated Evaluation Job]
    Eval -->|Toxicity & ROUGE Scores| Registry[SageMaker Model Registry]
    
    Registry -->|Status: APPROVED| Canary[Canary Deployment Manager]
    Canary -->|10% Traffic| Endpoint[Production Endpoint]
    Canary -->|50% Traffic| Endpoint
    Canary -->|100% Full Rollout| Endpoint
    
    CloudWatch[CloudWatch Alarm] -->|Trigger 5xx Error| Rollback[Automated Rollback to 0%]
```

---

## Canary Traffic Shifting Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Admin as MLOps Engineer
    participant Registry as SageMaker Model Registry
    participant Canary as Canary Deployment Manager
    participant Endpoint as Production Endpoint
    participant CW as CloudWatch Alarms

    Admin->>Registry: Approve Model Package Version 2
    Registry-->>Canary: Trigger Canary Deployment (V2)
    Canary->>Endpoint: Shift 10% Traffic to V2
    Endpoint-->>Canary: Metrics Healthy (P99 Latency 24.5ms)
    Canary->>Endpoint: Shift 50% Traffic to V2
    alt Alarm Triggered
        CW->>Canary: High5xxErrorRate Alarm Triggered!
        Canary->>Endpoint: Rollback Traffic to 0% (V1 Restored)
    else All Steps Healthy
        Canary->>Endpoint: Shift 100% Traffic to V2
```
---

## Live Dashboard Visual Demonstrations

### 1. Bedrock Fine-Tuning Execution
![Bedrock Fine-Tuning](assets/mlops_bedrock_finetuning.png)

### 2. Automated Model Evaluation Report & Quality Gate
![Model Evaluation](assets/mlops_model_evaluation.png)

### 3. SageMaker Model Registry Governance Catalog
![Model Registry](assets/mlops_model_registry.png)

### 4. Zero-Downtime Canary Traffic Shift (10% -> 50% -> 100%)
![Canary Traffic Shift](assets/mlops_canary_deployment.png)

### 5. CloudWatch Alarm Automated Rollback Simulation
![Canary Rollback](assets/mlops_canary_rollback.png)

