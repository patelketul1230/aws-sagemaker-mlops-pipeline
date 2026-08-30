data "archive_file" "lambda_zip" {
  type        = "zip"
  output_path = "${path.module}/../lambda_function.zip"
  source_dir  = "${path.module}/.."
  excludes = [
    "terraform",
    ".git",
    ".venv",
    ".pytest_cache",
    "docs",
    "tests"
  ]
}

resource "aws_lambda_function" "sagemaker_mlops_pipeline" {
  filename         = data.archive_file.lambda_zip.output_path
  function_name    = "mlops-pipeline-${var.environment}"
  role             = aws_iam_role.lambda_exec_role.arn
  handler          = "src.server.handler"
  runtime          = "python3.11"
  memory_size      = 512
  timeout          = 30
  source_code_hash = data.archive_file.lambda_zip.output_base64sha256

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
