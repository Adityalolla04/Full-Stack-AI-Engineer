terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "learning_plan" {
  input = {
    environment = "local-study"
    replica_goal = 2
    change_reason = "practice reviewing desired state"
  }
}

output "planned_learning_settings" {
  value = terraform_data.learning_plan.output
}
