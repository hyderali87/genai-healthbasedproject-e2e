from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_retrieve():
    r = client.post("/retrieve", json={"query":"policy"})
    assert r.status_code == 200
