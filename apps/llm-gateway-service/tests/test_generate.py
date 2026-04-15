from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_generate():
    r = client.post("/generate", json={"prompt":"hello"})
    assert r.status_code == 200
