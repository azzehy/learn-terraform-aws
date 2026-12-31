resource "aws_lambda_function_url" "web" {
  function_name = aws_lambda_function.web.function_name
  authorization_type = "NONE"
}

resource "aws_lambda_permission" "public_url" {
  statement_id = "AllowPublicUrl"
  action = "lambda:InvokeFunctionUrl"
  function_name = aws_lambda_function.web.function_name
  principal = "*"
  function_url_auth_type = "NONE"
}

resource "aws_lambda_permission" "public_invoke" {
  statement_id = "AllowPublicInvokeViaUrl"
  action = "lambda:InvokeFunction"
  function_name = aws_lambda_function.web.function_name
  principal = "*"
  invoked_via_function_url = true
}