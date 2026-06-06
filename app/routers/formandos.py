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
    return list(formandos_db.values())


@router.get("/{formando_id}", response_model=FormandoResponse)
def obter_formando(formando_id: int):
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    return formandos_db[formando_id]


@router.post("/", response_model=FormandoResponse, status_code=201)
def criar_formando(formando: FormandoCreate):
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
    if formando_id not in formandos_db:
        raise HTTPException(
            status_code=404,
            detail=f"Formando com ID {formando_id} não encontrado"
        )
    
    del formandos_db[formando_id]
