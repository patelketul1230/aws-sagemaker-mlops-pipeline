output "api_endpoint" {
  value       = aws_apigatewayv2_api.http_api.api_endpoint
  description = "HTTP API Gateway live endpoint for MLOps Pipeline"
}

output "model_package_group_name" {
  value       = aws_sagemaker_model_package_group.bedrock_model_group.model_package_group_name
  description = "SageMaker Model Package Group Name"
}

output "lambda_function_arn" {
  value       = aws_lambda_function.sagemaker_mlops_pipeline.arn
  description = "Lambda MLOps Handler Function ARN"
}

output "cloudwatch_log_group" {
  value       = aws_cloudwatch_log_group.lambda_log_group.name
  description = "CloudWatch Log Group Name"
}
