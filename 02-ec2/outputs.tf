output "ami_name" {
  description = "Name of the server image found"
  value = data.aws_ami.amazon_linux.name
}