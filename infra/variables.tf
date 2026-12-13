variable "project_name" {
  description = "Название учебного проекта"
  type        = string
  default     = "cloud-catalog"
}

variable "environment" {
  description = "Среда: dev или prod"
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "prod"], var.environment)
    error_message = "environment должен быть dev или prod."
  }
}

variable "app_port" {
  description = "Порт приложения"
  type        = number
  default     = 5000
}

variable "owner" {
  description = "Условный идентификатор владельца (без персональных данных)"
  type        = string
  default     = "student-isr262dk-03"
}
