# Deployment Architecture

- Private regional GKE cluster
- Separate node pools for app, worker, and GPU inference
- Argo CD for GitOps deployment
- Artifact Registry for images and model containers
- Workload Identity for pod to GCP auth
