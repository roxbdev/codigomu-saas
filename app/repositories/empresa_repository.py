# app/repositories/empresa_repository.py
from sqlalchemy.orm import Session
from app.models.empresa import Empresa

def get_all(db: Session):
    return db.query(Empresa).all()

def get_by_id(db: Session, empresa_id: int):
    return db.query(Empresa).filter(Empresa.id == empresa_id).first()

def create(db: Session, nombre: str, dominio: str = None):
    empresa = Empresa(nombre=nombre, dominio=dominio)
    db.add(empresa)
    db.commit()
    db.refresh(empresa)
    return empresa

def update(db: Session, empresa_id: int, nombre: str = None, dominio: str = None):
    empresa = get_by_id(db, empresa_id)
    if not empresa:
        return None
    if nombre:
        empresa.nombre = nombre
    if dominio:
        empresa.dominio = dominio
    db.commit()
    db.refresh(empresa)
    return empresa

def delete(db: Session, empresa_id: int):
    empresa = get_by_id(db, empresa_id)
    if not empresa:
        return None
    db.delete(empresa)
    db.commit()
    return empresa