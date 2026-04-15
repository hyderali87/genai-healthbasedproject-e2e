from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="evaluation-service", version="0.1.0", description="Evaluation")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "evaluation-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "evaluation"}

@app.post("/score")
def handle(payload: Payload):
    return {"groundedness":0.92,"relevance":0.91}
