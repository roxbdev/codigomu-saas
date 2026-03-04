# app/repositories/role_repository.py
from app.models.role import Role

def get_by_id(db, role_id: int) -> Role:
    return db.query(Role).filter(Role.id == role_id).first()

def get_by_name(db, name: str) -> Role:
    return db.query(Role).filter(Role.name == name).first()

def get_all(db) -> list[Role]:
    return db.query(Role).all()