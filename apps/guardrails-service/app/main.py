from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="guardrails-service", version="0.1.0", description="Guardrails")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "guardrails-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "safety"}

@app.post("/check")
def handle(payload: Payload):
    return {"allowed":true,"issues":[]}
