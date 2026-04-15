module "noop" { source = "../../modules/network" project_id = var.project_id region = var.region network_name = "genai-staging-vpc" }
