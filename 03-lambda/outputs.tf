output "website_url" {
  description = "Address of the web app"
  value       = aws_lambda_function_url.web.function_url
}