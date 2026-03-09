from sqlalchemy.orm import Session

from app.core.exceptions import ExcecaoConflito, ExcecaoNaoEncontrado
from app.entities.course import Course
from app.entities.enrollment import Enrollment
from app.entities.user import User
from app.repositories.course_repository import RepositorioCurso
from app.repositories.enrollment_repository import RepositorioMatricula
from app.repositories.user_repository import RepositorioUsuario
from app.schemas.enrollment import EnrollmentCreate


class CasoDeUsoMatricula:
    def __init__(self, sessao: Session) -> None:
        self.repositorio_matricula = RepositorioMatricula(sessao)
        self.repositorio_usuario = RepositorioUsuario(sessao)
        self.repositorio_curso = RepositorioCurso(sessao)

    def criar_matricula(self, dados_matricula: EnrollmentCreate) -> Enrollment:
        usuario = self.repositorio_usuario.obter_por_id(dados_matricula.user_id)
        if not usuario:
            raise ExcecaoNaoEncontrado("User not found")

        curso = self.repositorio_curso.obter_por_id(dados_matricula.course_id)
        if not curso:
            raise ExcecaoNaoEncontrado("Course not found")

        matricula_duplicada = self.repositorio_matricula.obter_por_usuario_e_curso(
            id_usuario=dados_matricula.user_id,
            id_curso=dados_matricula.course_id,
        )
        if matricula_duplicada:
            raise ExcecaoConflito("Enrollment already exists")

        return self.repositorio_matricula.criar(
            id_usuario=dados_matricula.user_id,
            id_curso=dados_matricula.course_id,
        )

    def obter_cursos_do_usuario(self, id_usuario: int) -> tuple[User, list[Course]]:
        usuario = self.repositorio_usuario.obter_por_id(id_usuario)
        if not usuario:
            raise ExcecaoNaoEncontrado("User not found")

        cursos = self.repositorio_matricula.listar_cursos_por_usuario(id_usuario)
        return usuario, cursos
