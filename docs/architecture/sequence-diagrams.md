# Runtime Request Flow

1. User request reaches API gateway.
2. api-service validates request and forwards to query-router-service.
3. query-router-service chooses internal RAG, external retrieval, or hybrid mode.
4. context-fusion-service merges evidence.
5. guardrails-service performs pre-checks.
6. llm-gateway-service calls fine-tuned-llm-serving.
7. evaluation-service can score traces asynchronously.
