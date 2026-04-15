from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="llm-gateway-service", version="0.1.0", description="LLM gateway")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "llm-gateway-service"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "application"}

@app.post("/generate")
def handle(payload: Payload):
    return {"provider":"local-ft-llm","completion":"generated answer"}
