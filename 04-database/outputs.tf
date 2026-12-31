output "database_endpoint" {
  description = "Private address of the database"
  value       = aws_db_instance.main.endpoint
}

output "password_secret_arn" {
  description = "Where AWS stores the database password"
  value       = aws_db_instance.main.master_user_secret[0].secret_arn
}