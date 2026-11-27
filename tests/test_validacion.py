from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_id_invalido_da_error_422():
    r = client.get("/questions/abc")
    assert r.status_code == 422

def test_id_inexistente_da_404():
    r = client.get("/questions/999999")
    assert r.status_code == 404

def test_post_sin_question_da_422():
    r = client.post("/questions", json={})
    assert r.status_code == 422