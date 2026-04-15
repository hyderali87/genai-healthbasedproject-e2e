from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_fetch():
    r = client.post("/fetch", json={"query":"latest guideline"})
    assert r.status_code == 200
