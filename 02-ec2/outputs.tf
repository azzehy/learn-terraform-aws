output "ami_name" {
  description = "Name of the server image found"
  value = data.aws_ami.amazon_linux.name
}

output "website_url" {
  description = "Address of the web page"
  value = "http://${aws_instance.web.public_ip}"
}