"""
Aplicação principal FastAPI para gerenciamento de Formatura.

Padrão arquitetural:
- Poetry: Gerenciamento de dependências
- FastAPI: Framework web assíncrono
- Pydantic: Validação de dados
- Routers: Segregação de rotas em módulos
- Schemas: Validação centralizada com Pydantic
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.routers import formandos, convites

# Criação da aplicação FastAPI
app = FastAPI(
    title="API de Gerenciamento de Formatura",
    description="API REST para gerenciamento de formandos e convites",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

# Registro dos routers
app.include_router(formandos.router)
app.include_router(convites.router)


@app.get("/", tags=["root"])
def raiz():
    """
    Rota raiz que retorna informações sobre a API.
    
    Acesse /docs para a documentação interativa (Swagger UI).
    """
    return {
        "mensagem": "Bem-vindo à API de Gerenciamento de Formatura",
        "versao": "1.0.0",
        "documentacao": "/docs",
        "endpoints": {
            "formandos": "/formandos",
            "convites": "/convites",
        }
    }


@app.get("/saude", tags=["root"])
def verificar_saude():
    """
    Verificar se a API está operacional (health check).
    
    Retorna status HTTP 200 se tudo está funcionando.
    """
    return {"status": "operacional"}


@app.exception_handler(Exception)
async def manipulador_excecao_global(request, exc):
    """Manipulador global de exceções não previstas."""
    return JSONResponse(
        status_code=500,
        content={"detalhe": "Erro interno do servidor"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
