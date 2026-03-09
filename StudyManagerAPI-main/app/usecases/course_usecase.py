from sqlalchemy.orm import Session

from app.core.exceptions import ExcecaoNaoEncontrado
from app.entities.course import Course
from app.repositories.course_repository import RepositorioCurso
from app.schemas.course import CourseCreate, CourseUpdate


class CasoDeUsoCurso:
    def __init__(self, sessao: Session) -> None:
        self.repositorio_curso = RepositorioCurso(sessao)

    def criar_curso(self, dados_curso: CourseCreate) -> Course:
        return self.repositorio_curso.criar(
            titulo=dados_curso.title,
            descricao=dados_curso.description,
            carga_horaria=dados_curso.workload,
        )

    def listar_cursos(self) -> list[Course]:
        return self.repositorio_curso.listar_todos()

    def obter_curso(self, id_curso: int) -> Course:
        curso = self.repositorio_curso.obter_por_id(id_curso)
        if not curso:
            raise ExcecaoNaoEncontrado("Course not found")
        return curso

    def atualizar_curso(self, id_curso: int, dados_curso: CourseUpdate) -> Course:
        curso = self.obter_curso(id_curso)
        return self.repositorio_curso.atualizar(
            curso=curso,
            titulo=dados_curso.title,
            descricao=dados_curso.description,
            carga_horaria=dados_curso.workload,
        )

    def remover_curso(self, id_curso: int) -> None:
        curso = self.obter_curso(id_curso)
        self.repositorio_curso.remover(curso)
