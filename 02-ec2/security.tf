resource "aws_security_group" "web" {
  name = "terraform-web"
  description = "Allow web traffic to the server"
}

resource "aws_vpc_security_group_ingress_rule" "http" {
  security_group_id = aws_security_group.web.id
  description = "Web traffic from anywhere"
  cidr_ipv4 = "0.0.0.0/0"
  from_port = 80
  to_port = 80
  ip_protocol = "tcp"
}

resource "aws_vpc_security_group_egress_rule" "all" {
  security_group_id = aws_security_group.web.id
  description = "Let the server reach the internet"
  cidr_ipv4 = "0.0.0.0/0"
  ip_protocol = "-1"
}