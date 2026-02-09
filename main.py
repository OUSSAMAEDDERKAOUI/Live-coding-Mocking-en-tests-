from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from service import get_user_name

app = FastAPI()

# Dependency placeholder pour DB session
def get_db():
    """
    Ici, normalement on retourne une session SQLAlchemy.
    Pour le test avec mock, on n'aura pas besoin de la vraie BDD.
    """
    raise RuntimeError("DB session not configured for runtime. Use dependency overrides in tests.")


@app.get("/users/{user_id}")
def read_user(user_id: int, db: Session = Depends(get_db)):
    return {"name": get_user_name(db, user_id)}
