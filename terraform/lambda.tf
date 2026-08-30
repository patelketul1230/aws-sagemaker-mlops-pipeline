resource "aws_lambda_function" "sagemaker_mlops_pipeline" {
  filename         = "${path.module}/../lambda_function.zip"
  function_name    = "mlops-pipeline-${var.environment}"
  role             = aws_iam_role.lambda_exec_role.arn
  handler          = "src.server.handler"
  runtime          = "python3.12"
  memory_size      = 512
  timeout          = 30
  source_code_hash = filebase64sha256("${path.module}/../lambda_function.zip")

  environment {
    variables = {
      ENVIRONMENT              = var.environment
      MODEL_PACKAGE_GROUP_NAME = aws_sagemaker_model_package_group.bedrock_model_group.model_package_group_name
    }
  }

  depends_on = [
    aws_iam_role_policy_attachment.lambda_mlops_attach,
    aws_cloudwatch_log_group.lambda_log_group
  ]
}

resource "aws_cloudwatch_log_group" "lambda_log_group" {
  name              = "/aws/lambda/mlops-pipeline-${var.environment}"
  retention_in_days = 7
}
