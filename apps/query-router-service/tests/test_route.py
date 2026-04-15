from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_route():
    r = client.post("/route", json={"query":"hello","allow_external":True})
    assert r.status_code == 200
