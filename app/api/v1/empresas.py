# app/api/v1/empresas.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.repositories import empresa_repository
from app.schemas.empresa_schema import EmpresaCreate, EmpresaUpdate, EmpresaResponse
from app.dependencies.auth_dependencies import require_role
#from typing import list

router = APIRouter(prefix="/empresas", tags=["Empresas"])

@router.get("/", response_model=list[EmpresaResponse])
def get_empresas(db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    return empresa_repository.get_all(db)

@router.get("/{empresa_id}", response_model=EmpresaResponse)
def get_empresa(empresa_id: int, db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    empresa = empresa_repository.get_by_id(db, empresa_id)
    if not empresa:
        raise HTTPException(status_code=404, detail="Empresa no encontrada")
    return empresa

@router.post("/", response_model=EmpresaResponse)
def create_empresa(data: EmpresaCreate, db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    return empresa_repository.create(db, data.nombre, data.dominio)

@router.put("/{empresa_id}", response_model=EmpresaResponse)
def update_empresa(empresa_id: int, data: EmpresaUpdate, db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    empresa = empresa_repository.update(db, empresa_id, data.nombre, data.dominio)
    if not empresa:
        raise HTTPException(status_code=404, detail="Empresa no encontrada")
    return empresa

@router.delete("/{empresa_id}")
def delete_empresa(empresa_id: int, db: Session = Depends(get_db), _=Depends(require_role("admin"))):
    empresa = empresa_repository.delete(db, empresa_id)
    if not empresa:
        raise HTTPException(status_code=404, detail="Empresa no encontrada")
    return {"message": f"Empresa '{empresa.nombre}' eliminada"}