output "network_name" { value = google_compute_network.this.name }
output "subnet_name" { value = google_compute_subnetwork.gke.name }
output "pods_range_name" { value = "pods-range" }
output "services_range_name" { value = "services-range" }
