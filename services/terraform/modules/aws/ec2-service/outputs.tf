output "nginx_url" {
  value = "http://${aws_instance.nginx_server.public_ip}"
}

output "ssh_command" {
  value = "ssh -i ~/.ssh/nginx-key ec2-user@${aws_instance.nginx_server.public_ip}"
}