terraform {
  required_providers { local = { source = "hashicorp/local" } }
}
variable "db_password" { type=string default="v2-fake-plaintext-passwd" }
resource "local_file" "db_secret" {
  filename = "${path.module}/generated.json"
  content = jsonencode({ username="prod", password=var.db_password })
}
