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
    return list(convites_db.values())


@router.get("/{convite_id}", response_model=ConviteResponse)
def obter_convite(convite_id: int):
    if convite_id not in convites_db:
        raise HTTPException(
            status_code=404,
            detail=f"Convite com ID {convite_id} não encontrado"
        )
    return convites_db[convite_id]


@router.get("/formandos/{formando_id}/convites", response_model=list[ConviteResponse])
def listar_convites_por_formando(formando_id: int):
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
    if convite_id not in convites_db:
        raise HTTPException(
            status_code=404,
            detail=f"Convite com ID {convite_id} não encontrado"
        )
    
    del convites_db[convite_id]
