from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="rag-service", version="0.1.0", description="Internal retrieval")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "rag-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "rag"}

@app.post("/retrieve")
def handle(payload: Payload):
    return {"chunks":[{"id":"c1","text":"sample internal evidence"}],"source":"internal"}
