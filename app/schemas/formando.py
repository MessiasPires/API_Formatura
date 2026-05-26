"""Esquemas de validação para a entidade Formando."""

from pydantic import BaseModel, Field


class FormandoBase(BaseModel):
    """Esquema base para Formando com atributos comuns."""
    nome: str = Field(..., min_length=1, max_length=150, description="Nome do formando")
    matricula: str = Field(..., min_length=1, max_length=50, description="Número de matrícula")
    curso: str = Field(..., min_length=1, max_length=150, description="Curso do formando")
    ativo: bool = Field(default=True, description="Se está ativo/inscrito")


class FormandoCreate(FormandoBase):
    """Esquema para criar um novo formando."""
    pass


class FormandoUpdate(BaseModel):
    """Esquema para atualizar um formando (todos os campos opcionais)."""
    nome: str | None = Field(None, min_length=1, max_length=150)
    matricula: str | None = Field(None, min_length=1, max_length=50)
    curso: str | None = Field(None, min_length=1, max_length=150)
    ativo: bool | None = None


class FormandoResponse(FormandoBase):
    """Esquema para resposta de Formando (inclui ID)."""
    id: int

    class Config:
        from_attributes = True
