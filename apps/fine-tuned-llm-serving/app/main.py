from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="fine-tuned-llm-serving", version="0.1.0", description="Model serving")

class Payload(BaseModel):
    query: str | None = None
    context: list[str] | None = None

@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "fine-tuned-llm-serving"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "namespace": "model-serving"}

@app.post("/generate")
def handle(payload: Payload):
    return {"text":"fine-tuned model output"}
