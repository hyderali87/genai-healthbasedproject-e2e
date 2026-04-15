from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_evaluate():
    r = client.post("/evaluate", json={"answer":"stub"})
    assert r.status_code == 200
