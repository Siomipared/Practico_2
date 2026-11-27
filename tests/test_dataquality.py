from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_calidad_de_datos():
    r = client.get("/questions?limit=100")
    assert r.status_code == 200
    data = r.json()

    ids = []
    for q in data:
        # No puede haber id nulo
        assert q.get("id") is not None
        ids.append(q["id"])
        # No puede haber pregunta vacía
        assert q.get("question") is not None
        assert str(q.get("question")).strip() != ""

    # No puede haber ids duplicados
    assert len(ids) == len(set(ids))

def test_datos_creados_tienen_calidad():
    payload = {"question": "¿Color del cielo?", "answer": "Azul", "category": "general", "source": "test"}
    r = client.post("/questions", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert data["id"] is not None
    assert data["question"] == "¿Color del cielo?"
    assert data["answer"] == "Azul"
    assert data["category"] == "general"
    assert data["source"] == "test"