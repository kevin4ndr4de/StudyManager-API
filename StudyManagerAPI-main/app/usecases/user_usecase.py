from sqlalchemy.orm import Session

from app.core.exceptions import ExcecaoConflito, ExcecaoNaoEncontrado
from app.entities.user import User
from app.repositories.user_repository import RepositorioUsuario
from app.schemas.user import UserCreate, UserUpdate


class CasoDeUsoUsuario:
    def __init__(self, sessao: Session) -> None:
        self.repositorio_usuario = RepositorioUsuario(sessao)

    def criar_usuario(self, dados_usuario: UserCreate) -> User:
        usuario_existente = self.repositorio_usuario.obter_por_email(dados_usuario.email)
        if usuario_existente:
            raise ExcecaoConflito("Email already registered")

        return self.repositorio_usuario.criar(nome=dados_usuario.name, email=dados_usuario.email)

    def listar_usuarios(self) -> list[User]:
        return self.repositorio_usuario.listar_todos()

    def obter_usuario(self, id_usuario: int) -> User:
        usuario = self.repositorio_usuario.obter_por_id(id_usuario)
        if not usuario:
            raise ExcecaoNaoEncontrado("User not found")
        return usuario

    def atualizar_usuario(self, id_usuario: int, dados_usuario: UserUpdate) -> User:
        usuario = self.obter_usuario(id_usuario)

        usuario_com_mesmo_email = self.repositorio_usuario.obter_por_email(dados_usuario.email)
        if usuario_com_mesmo_email and usuario_com_mesmo_email.id != usuario.id:
            raise ExcecaoConflito("Email already registered")

        return self.repositorio_usuario.atualizar(
            usuario=usuario,
            nome=dados_usuario.name,
            email=dados_usuario.email,
        )

    def remover_usuario(self, id_usuario: int) -> None:
        usuario = self.obter_usuario(id_usuario)
        self.repositorio_usuario.remover(usuario)
