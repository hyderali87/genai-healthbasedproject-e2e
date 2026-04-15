from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="context-fusion-service", version="0.1.0", description="Context fusion")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "context-fusion-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "application"}

@app.post("/fuse")
def handle(payload: Payload):
    return {"context":["internal evidence","external evidence"],"token_budget":4096}
