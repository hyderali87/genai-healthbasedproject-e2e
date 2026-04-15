from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="external-retrieval-service", version="0.1.0", description="External retrieval")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "external-retrieval-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "external-access"}

@app.post("/search")
def handle(payload: Payload):
    return {"results":[{"url":"https://example.com","title":"sample"}],"source":"external"}
