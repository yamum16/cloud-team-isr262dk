output "config_path" {
  description = "Путь к созданному файлу конфигурации"
  value       = local_file.app_config.filename
}

output "environment" {
  value = var.environment
}

output "owner" {
  value = var.owner
}
