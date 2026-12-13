# Учебный ресурс: файл конфигурации окружения, которым управляет Terraform
resource "local_file" "app_config" {
  filename        = "${path.module}/generated/${var.environment}.env"
  file_permission = "0644"
  content         = <<-EOT
    # Файл создан Terraform, вручную не редактировать
    PROJECT=${var.project_name}
    ENVIRONMENT=${var.environment}
    PORT=${var.app_port}
    OWNER=${var.owner}
  EOT
}

resource "local_file" "readme" {
  filename = "${path.module}/generated/README.txt"
  content  = "Окружение ${var.environment} проекта ${var.project_name}, владелец ${var.owner}.\n"
}
