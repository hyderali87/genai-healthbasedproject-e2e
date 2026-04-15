from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="api-service", version="0.1.0", description="API orchestrator")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "api-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "application"}

@app.post("/v1/query")
def handle(payload: Payload):
    return {"mode":"hybrid","answer":"stub response","citations":[],"trace_id":"trace-001"}
