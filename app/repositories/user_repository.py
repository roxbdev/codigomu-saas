# app/repositories/user_repository.py
from app.models.user import User

def create_user(db, email: str, hashed_password: str) -> User:
    user = User(email=email, hashed_password=hashed_password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_email(db, email: str) -> User:
    return db.query(User).filter(User.email == email).first()

def get_by_id(db, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id).first()

def get_all(db) -> list[User]:
    return db.query(User).all()