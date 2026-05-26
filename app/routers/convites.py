"""Rotas para gerenciamento de Convites."""

from fastapi import APIRouter, HTTPException

from app.schemas.convite import ConviteCreate, ConviteUpdate, ConviteResponse
from app.routers.formandos import formandos_db

router = APIRouter(
    prefix="/convites",
    tags=["convites"],
    responses={404: {"description": "Convite não encontrado"}},
)

# Armazenamento em memória (simulando um banco de dados)
convites_db = {}
convite_id_counter = 1


@router.get("/", response_model=list[ConviteResponse])
def listar_convites():
    """
    Listar todos os convites.
    
    Retorna uma lista com todos os convites cadastrados.
    """
    return list(convites_db.values())


@router.get("/{convite_id}", response_model=ConviteResponse)
def obter_convite(convite_id: int):
    """
    Obter um convite específico pelo ID.
    
    - **convite_id**: ID do convite a ser recuperado
    
    Retorna os detalhes do convite ou erro 404 se não encontrado.
    """
    if convite_id not in convites_db:
        raise HTTPException(
            status_code=404,
            detail=f"Convite com ID {convite_id} não encontrado"
        )
    return convites_db[convite_id]


@router.get("/formandos/{formando_id}/convites", response_model=list[ConviteResponse])
def listar_convites_por_formando(formando_id: int):
    """
    Listar todos os convites de um formando específico.
    
    - **formando_id**: ID do formando
    
    Retorna todos os convites associados ao formando.
    """
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    
    convites_formando = [
        conv for conv in convites_db.values()
        if conv["formando_id"] == formando_id
    ]
    return convites_formando


@router.post("/", response_model=ConviteResponse, status_code=201)
def criar_convite(convite: ConviteCreate):
    """
    Criar um novo convite.
    
    - **formando_id**: ID do formando (obrigatório)
    - **nome_convidado**: Nome do convidado (obrigatório)
    - **email**: Email do convidado (obrigatório)
    - **confirmado**: Se confirmou presença (padrão: false)
    
    Retorna o convite criado com ID gerado automaticamente.
    """
    # Validar se o formando existe
    if convite.formando_id not in formandos_db:
        raise HTTPException(
            status_code=400,
            detail=f"Formando com ID {convite.formando_id} não existe"
        )
    
    global convite_id_counter
    novo_id = convite_id_counter
    convite_id_counter += 1
    
    novo_convite = {
        "id": novo_id,
        **convite.model_dump()
    }
    convites_db[novo_id] = novo_convite
    
    return novo_convite


@router.put("/{convite_id}", response_model=ConviteResponse)
def atualizar_convite(convite_id: int, convite_atualizado: ConviteUpdate):
    """
    Atualizar um convite existente.
    
    - **convite_id**: ID do convite a atualizar
    - **convite_atualizado**: Dados a atualizar (todos opcionais)
    
    Retorna o convite atualizado ou erro 404 se não encontrado.
    """
    if convite_id not in convites_db:
        raise HTTPException(
            status_code=404,
            detail=f"Convite com ID {convite_id} não encontrado"
        )
    
    # Validar formando se for atualizado
    if convite_atualizado.formando_id is not None:
        if convite_atualizado.formando_id not in formandos_db:
            raise HTTPException(
                status_code=400,
                detail=f"Formando com ID {convite_atualizado.formando_id} não existe"
            )
    
    convite_existente = convites_db[convite_id]
    dados_atualizacao = convite_atualizado.model_dump(exclude_unset=True)
    convite_existente.update(dados_atualizacao)
    
    return convite_existente


@router.delete("/{convite_id}", status_code=204)
def deletar_convite(convite_id: int):
    """
    Deletar um convite.
    
    - **convite_id**: ID do convite a deletar
    
    Retorna 204 No Content se bem-sucedido, ou 404 se não encontrado.
    """
    if convite_id not in convites_db:
        raise HTTPException(
            status_code=404,
            detail=f"Convite com ID {convite_id} não encontrado"
        )
    
    del convites_db[convite_id]
