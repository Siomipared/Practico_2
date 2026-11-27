from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_api_esta_viva():
    r = client.get("/")
    assert r.status_code == 200

def test_questions_esta_viva():
    r = client.get("/questions")
    assert r.status_code == 200

def test_docs_esta_viva():
    r = client.get("/docs")
    assert r.status_code == 200