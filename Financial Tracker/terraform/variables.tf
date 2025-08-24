variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "financial-tracker"
}

variable "ecr_repository_name" {
  description = "Name of the ECR repository"
  type        = string
  default     = "financial-tracker"
}

variable "lambda_function_name" {
  description = "Name of the Lambda function"
  type        = string
  default     = "financial-tracker"
}

variable "db_identifier" {
  description = "RDS instance identifier"
  type        = string
  default     = "financial-tracker-db"
}

variable "db_name" {
  description = "Database name"
  type        = string
  default     = "financial_tracker"
}

variable "db_username" {
  description = "Database username"
  type        = string
  default     = "postgres"
}

variable "db_password" {
  description = "Database password"
  type        = string
  sensitive   = true
}

variable "db_instance_class" {
  description = "RDS instance class"
  type        = string
  default     = "db.t3.micro"
}

variable "vpc_id" {
  description = "VPC ID for the resources"
  type        = string
}

variable "subnet_ids" {
  description = "List of subnet IDs"
  type        = list(string)
}

variable "vpc_cidr" {
  description = "VPC CIDR block"
  type        = string
  default     = "10.0.0.0/16"
}
