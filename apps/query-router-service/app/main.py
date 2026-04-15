from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="query-router-service", version="0.1.0", description="Query router")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "query-router-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "application"}

@app.post("/route")
def handle(payload: Payload):
    return {"route":"hybrid","reasons":["internal","external"]}
