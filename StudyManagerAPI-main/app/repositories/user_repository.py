from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.user import User


class RepositorioUsuario:
    def __init__(self, sessao: Session) -> None:
        self.sessao = sessao

    def criar(self, nome: str, email: str) -> User:
        usuario = User(name=nome, email=email)
        self.sessao.add(usuario)
        self.sessao.commit()
        self.sessao.refresh(usuario)
        return usuario

    def listar_todos(self) -> list[User]:
        consulta = select(User).order_by(User.id)
        return list(self.sessao.scalars(consulta).all())

    def obter_por_id(self, id_usuario: int) -> User | None:
        return self.sessao.get(User, id_usuario)

    def obter_por_email(self, email: str) -> User | None:
        consulta = select(User).where(User.email == email)
        return self.sessao.scalars(consulta).first()

    def atualizar(self, usuario: User, nome: str, email: str) -> User:
        usuario.name = nome
        usuario.email = email
        self.sessao.commit()
        self.sessao.refresh(usuario)
        return usuario

    def remover(self, usuario: User) -> None:
        self.sessao.delete(usuario)
        self.sessao.commit()
