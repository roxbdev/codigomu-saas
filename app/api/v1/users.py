# app/api/v1/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.dependencies.auth_dependencies import get_current_user, require_role
from app.repositories import user_repository, role_repository
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me")
def read_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "roles": [role.name for role in current_user.roles]
    }

@router.get("/", dependencies=[Depends(require_role("admin"))])
def get_users(db: Session = Depends(get_db)):
    users = user_repository.get_all(db)
    return [{"id": u.id, "email": u.email, "roles": [r.name for r in u.roles]} for u in users]

@router.post("/{user_id}/roles/{role_id}", dependencies=[Depends(require_role("admin"))])
def assign_role(user_id: int, role_id: int, db: Session = Depends(get_db)):
    user = user_repository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    role = role_repository.get_by_id(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Rol no encontrado")

    if role in user.roles:
        raise HTTPException(status_code=400, detail="El usuario ya tiene ese rol")

    user.roles.append(role)
    db.commit()
    return {"message": f"Rol '{role.name}' asignado a '{user.email}'"}

@router.delete("/{user_id}/roles/{role_id}", dependencies=[Depends(require_role("admin"))])
def remove_role(user_id: int, role_id: int, db: Session = Depends(get_db)):
    user = user_repository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    role = role_repository.get_by_id(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Rol no encontrado")

    if role not in user.roles:
        raise HTTPException(status_code=400, detail="El usuario no tiene ese rol")

    user.roles.remove(role)
    db.commit()
    return {"message": f"Rol '{role.name}' removido de '{user.email}'"}

@router.get("/admin-only")
def admin_panel(current_user: User = Depends(require_role("admin"))):
    return {"message": f"Bienvenido al panel admin, {current_user.email}"}

@router.get("/editor-only")
def editor_panel(current_user: User = Depends(require_role("editor", "admin"))):
    return {"message": f"Bienvenido al panel editor, {current_user.email}"}