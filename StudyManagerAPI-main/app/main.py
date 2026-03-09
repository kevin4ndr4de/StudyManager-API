import app.entities
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.controllers.course_controller import router as course_router
from app.controllers.enrollment_controller import router as enrollment_router
from app.controllers.user_controller import router as user_router
from app.core.exceptions import ExcecaoAplicacao
from app.core.responses import resposta_erro, resposta_sucesso
from app.infrastructure.database import Base, motor

app = FastAPI(title="StudyManager API", version="1.0.0")


@app.on_event("startup")
def ao_iniciar_aplicacao() -> None:
    Base.metadata.create_all(bind=motor)


@app.exception_handler(ExcecaoAplicacao)
def tratar_excecao_aplicacao(_: Request, excecao: ExcecaoAplicacao) -> JSONResponse:
    return JSONResponse(
        status_code=excecao.codigo_status,
        content=resposta_erro(mensagem=excecao.mensagem, dados=None),
    )


@app.exception_handler(RequestValidationError)
def tratar_excecao_validacao(_: Request, excecao: RequestValidationError) -> JSONResponse:
    primeiro_erro = excecao.errors()[0]["msg"] if excecao.errors() else "Invalid data in request"
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=resposta_erro(mensagem=f"Validation error: {primeiro_erro}", dados=None),
    )


@app.exception_handler(IntegrityError)
def tratar_excecao_integridade(_: Request, __: IntegrityError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content=resposta_erro(mensagem="Database constraint violation", dados=None),
    )


@app.exception_handler(HTTPException)
def tratar_excecao_http(_: Request, excecao: HTTPException) -> JSONResponse:
    detalhe = str(excecao.detail) if excecao.detail else "HTTP error"
    return JSONResponse(
        status_code=excecao.status_code,
        content=resposta_erro(mensagem=detalhe, dados=None),
    )


@app.exception_handler(Exception)
def tratar_excecao_inesperada(_: Request, __: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=resposta_erro(mensagem="Internal server error", dados=None),
    )


@app.get("/")
def verificar_saude() -> dict:
    return resposta_sucesso(mensagem="StudyManager API is running", dados=None)


app.include_router(user_router)
app.include_router(course_router)
app.include_router(enrollment_router)
