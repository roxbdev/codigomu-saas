# app/models/empresa.py
from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Empresa(Base):
    __tablename__ = "empresas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
    dominio = Column(String, unique=True, nullable=True)