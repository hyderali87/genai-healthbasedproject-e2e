# GenAI Enterprise Platform

Starter repository for a production-oriented GenAI platform on GKE with:
- fine-tuned LLM serving
- internal RAG
- controlled external retrieval
- LLMOps and GitOps automation
- governance, security, and observability scaffolding

## Quick start

1. Create a Python virtual environment.
2. Install service dependencies from the service you want to run.
3. Run `uvicorn app.main:app --reload` from that service directory.
4. Review Terraform under `infra/terraform/envs/dev` before applying.
5. Use Helm and Argo CD manifests under `platform/` for deployment wiring.
