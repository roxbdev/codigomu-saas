# app/schemas/empresa_schema.py
from pydantic import BaseModel
from typing import Optional

class EmpresaCreate(BaseModel):
    nombre: str
    dominio: Optional[str] = None

class EmpresaUpdate(BaseModel):
    nombre: Optional[str] = None
    dominio: Optional[str] = None

class EmpresaResponse(BaseModel):
    id: int
    nombre: str
    dominio: Optional[str] = None

    class Config:
        from_attributes = True