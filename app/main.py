from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import User, Base
from prometheus_client import Counter, generate_latest
from fastapi.responses import Response

app = FastAPI()

# Esto se usa para el monitoreo en Prometheus
USER_CREATED = Counter("user_created", "Number of users created")
#Conexion con la base de datos
Base.metadata.create_all(bind=engine)
#Abre y cierra la conexion con la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Traer todos los usuarios de la base de datos
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()

# Crear usuario
@app.post("/users")
def create_user(name: str, age: int, db: Session = Depends(get_db)):
    user = User(name=name, age=age)
    db.add(user)
    db.commit()
    db.refresh(user)
    USER_CREATED.inc()
    return user

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")