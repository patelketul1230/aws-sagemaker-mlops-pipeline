resource "aws_sagemaker_model_package_group" "bedrock_model_group" {
  model_package_group_name        = "enterprise-bedrock-models-${var.environment}"
  model_package_group_description = "SageMaker Model Package Group for Bedrock Fine-Tuned Models & Canary Deployments"
}
