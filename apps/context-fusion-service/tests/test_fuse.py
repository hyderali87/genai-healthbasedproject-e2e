from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_fuse():
    r = client.post("/fuse", json={"query":"q","internal_chunks":[],"external_chunks":[]})
    assert r.status_code == 200
