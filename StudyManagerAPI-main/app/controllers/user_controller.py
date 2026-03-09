from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from app.core.responses import resposta_sucesso
from app.infrastructure.database import obter_db
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.usecases.user_usecase import CasoDeUsoUsuario

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", status_code=status.HTTP_201_CREATED)
def criar_usuario(dados_usuario: UserCreate, sessao: Session = Depends(obter_db)) -> dict:
    usuario = CasoDeUsoUsuario(sessao).criar_usuario(dados_usuario)
    return resposta_sucesso(
        mensagem="User created successfully",
        dados=UserResponse.model_validate(usuario).model_dump(mode="json"),
    )


@router.get("", status_code=status.HTTP_200_OK)
def listar_usuarios(sessao: Session = Depends(obter_db)) -> dict:
    usuarios = CasoDeUsoUsuario(sessao).listar_usuarios()
    return resposta_sucesso(
        mensagem="Users listed successfully",
        dados=[UserResponse.model_validate(usuario).model_dump(mode="json") for usuario in usuarios],
    )


@router.get("/{user_id}", status_code=status.HTTP_200_OK)
def obter_usuario(user_id: int = Path(..., gt=0), sessao: Session = Depends(obter_db)) -> dict:
    usuario = CasoDeUsoUsuario(sessao).obter_usuario(user_id)
    return resposta_sucesso(
        mensagem="User found successfully",
        dados=UserResponse.model_validate(usuario).model_dump(mode="json"),
    )


@router.put("/{user_id}", status_code=status.HTTP_200_OK)
def atualizar_usuario(
    dados_usuario: UserUpdate,
    user_id: int = Path(..., gt=0),
    sessao: Session = Depends(obter_db),
) -> dict:
    usuario = CasoDeUsoUsuario(sessao).atualizar_usuario(user_id, dados_usuario)
    return resposta_sucesso(
        mensagem="User updated successfully",
        dados=UserResponse.model_validate(usuario).model_dump(mode="json"),
    )


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def remover_usuario(user_id: int = Path(..., gt=0), sessao: Session = Depends(obter_db)) -> dict:
    CasoDeUsoUsuario(sessao).remover_usuario(user_id)
    return resposta_sucesso(mensagem="User deleted successfully", dados=None)
