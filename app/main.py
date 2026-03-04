# app/main.py
from fastapi import FastAPI
from app.db.database import engine, Base
from app.db import base
from app.api.v1 import auth, users, empresas  # ← agrega empresas

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(empresas.router)  # ← agrega esta línea

@app.get("/")
def root():
    return {"message": "SaaS funcionando nivel empresa"}