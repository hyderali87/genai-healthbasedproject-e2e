from fastapi import FastAPI

app = FastAPI(title="fine-tuned-llm-serving")

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/generate")
def generate(payload: dict):
    return {"text": "stub generated text", "input": payload}
