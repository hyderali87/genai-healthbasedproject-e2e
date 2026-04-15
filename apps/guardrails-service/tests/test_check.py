from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_check():
    r = client.post("/check", json={"prompt":"hello"})
    assert r.status_code == 200
