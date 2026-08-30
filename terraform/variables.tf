variable "aws_region" {
  type        = string
  default     = "us-east-1"
  description = "AWS region for SageMaker & Bedrock MLOps pipeline"
}

variable "environment" {
  type        = string
  default     = "dev"
  description = "Deployment environment"
}

variable "project_name" {
  type        = string
  default     = "aws-sagemaker-mlops-pipeline"
  description = "Project resource naming prefix"
}
