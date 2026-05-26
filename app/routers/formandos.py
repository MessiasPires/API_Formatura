"""Rotas para gerenciamento de Formandos."""

from fastapi import APIRouter, HTTPException

from app.schemas.formando import FormandoCreate, FormandoUpdate, FormandoResponse

router = APIRouter(
    prefix="/formandos",
    tags=["formandos"],
    responses={404: {"description": "Formando não encontrado"}},
)

# Armazenamento em memória (simulando um banco de dados)
formandos_db = {}
formando_id_counter = 1


@router.get("/", response_model=list[FormandoResponse])
def listar_formandos():
    """
    Listar todos os formandos.
    
    Retorna uma lista com todos os formandos cadastrados.
    """
    return list(formandos_db.values())


@router.get("/{formando_id}", response_model=FormandoResponse)
def obter_formando(formando_id: int):
    """
    Obter um formando específico pelo ID.
    
    - **formando_id**: ID do formando a ser recuperado
    
    Retorna os detalhes do formando ou erro 404 se não encontrado.
    """
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    return formandos_db[formando_id]


@router.post("/", response_model=FormandoResponse, status_code=201)
def criar_formando(formando: FormandoCreate):
    """
    Criar um novo formando.
    
    - **nome**: Nome do formando (obrigatório)
    - **matricula**: Número de matrícula (obrigatório)
    - **curso**: Curso do formando (obrigatório)
    - **ativo**: Se está ativo (padrão: true)
    
    Retorna o formando criado com ID gerado automaticamente.
    """
    global formando_id_counter
    novo_id = formando_id_counter
    formando_id_counter += 1
    
    novo_formando = {
        "id": novo_id,
        **formando.model_dump()
    }
    formandos_db[novo_id] = novo_formando
    
    return novo_formando


@router.put("/{formando_id}", response_model=FormandoResponse)
def atualizar_formando(formando_id: int, formando_atualizado: FormandoUpdate):
    """
    Atualizar um formando existente.
    
    - **formando_id**: ID do formando a atualizar
    - **formando_atualizado**: Dados a atualizar (todos opcionais)
    
    Retorna o formando atualizado ou erro 404 se não encontrado.
    """
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    
    formando_existente = formandos_db[formando_id]
    dados_atualizacao = formando_atualizado.model_dump(exclude_unset=True)
    formando_existente.update(dados_atualizacao)
    
    return formando_existente


@router.delete("/{formando_id}", status_code=204)
def deletar_formando(formando_id: int):
    """
    Deletar um formando.
    
    - **formando_id**: ID do formando a deletar
    
    Retorna 204 No Content se bem-sucedido, ou 404 se não encontrado.
    """
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    
    del formandos_db[formando_id]
