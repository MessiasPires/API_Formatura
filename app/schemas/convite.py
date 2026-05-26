"""Esquemas de validação para a entidade Convite."""

from pydantic import BaseModel, EmailStr, Field


class ConviteBase(BaseModel):
    """Esquema base para Convite com atributos comuns."""
    formando_id: int = Field(..., gt=0, description="ID do formando")
    nome_convidado: str = Field(..., min_length=1, max_length=150, description="Nome do convidado")
    email: EmailStr = Field(..., description="Email do convidado")
    confirmado: bool = Field(default=False, description="Se confirmou presença")


class ConviteCreate(ConviteBase):
    """Esquema para criar um novo convite."""
    pass


class ConviteUpdate(BaseModel):
    """Esquema para atualizar um convite (todos os campos opcionais)."""
    formando_id: int | None = Field(None, gt=0)
    nome_convidado: str | None = Field(None, min_length=1, max_length=150)
    email: EmailStr | None = None
    confirmado: bool | None = None


class ConviteResponse(ConviteBase):
    """Esquema para resposta de Convite (inclui ID)."""
    id: int

    class Config:
        from_attributes = True
