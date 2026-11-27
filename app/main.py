from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db, engine
from app.models import Base, Question

app = FastAPI(title="Questions API", version="1.0.0")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Questions API funcionando", "endpoints": ["/questions", "/questions/{id}"]}

@app.get("/questions")
def list_questions(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    questions = db.query(Question).offset(skip).limit(limit).all()
    return questions

@app.get("/questions/{question_id}")
def get_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    return question

@app.post("/questions", status_code=201)
def create_question(payload: dict, db: Session = Depends(get_db)):
    # Solo usamos los campos que realmente existen en tu tabla Question
    valid_fields = {c.name for c in Question.__table__.columns} - {"id"}
    data = {k: v for k, v in payload.items() if k in valid_fields}

    if "question" not in data or not str(data["question"]).strip():
        raise HTTPException(status_code=422, detail="Falta el campo 'question'")

    new_question = Question(**data)
    db.add(new_question)
    db.commit()
    db.refresh(new_question)
    return new_question