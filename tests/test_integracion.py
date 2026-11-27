from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_flujo_crear_y_buscar():
    payload = {"question": "¿Capital de Argentina?", "answer": "Buenos Aires", "category": "geografia", "source": "test"}
    r = client.post("/questions", json=payload)
    assert r.status_code == 201
    created = r.json()
    assert created["question"] == "¿Capital de Argentina?"
    assert created["id"] is not None

    r2 = client.get(f"/questions/{created['id']}")
    assert r2.status_code == 200
    assert r2.json()["id"] == created["id"]

def test_flujo_crear_y_listar():
    payload = {"question": "¿Cuánto es 2+2?", "answer": "4", "category": "matematica", "source": "test"}
    r = client.post("/questions", json=payload)
    assert r.status_code == 201
    new_id = r.json()["id"]

    r2 = client.get("/questions?limit=100")
    assert r2.status_code == 200
    ids = [q["id"] for q in r2.json()]
    assert new_id in ids