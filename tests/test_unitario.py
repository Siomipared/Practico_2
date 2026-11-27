from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_responde_ok():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["message"] == "Questions API funcionando"

def test_list_questions_devuelve_lista():
    r = client.get("/questions")
    assert r.status_code == 200
    assert isinstance(r.json(), list)