from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.course import Course


class RepositorioCurso:
    def __init__(self, sessao: Session) -> None:
        self.sessao = sessao

    def criar(self, titulo: str, descricao: str, carga_horaria: int) -> Course:
        curso = Course(title=titulo, description=descricao, workload=carga_horaria)
        self.sessao.add(curso)
        self.sessao.commit()
        self.sessao.refresh(curso)
        return curso

    def listar_todos(self) -> list[Course]:
        consulta = select(Course).order_by(Course.id)
        return list(self.sessao.scalars(consulta).all())

    def obter_por_id(self, id_curso: int) -> Course | None:
        return self.sessao.get(Course, id_curso)

    def atualizar(self, curso: Course, titulo: str, descricao: str, carga_horaria: int) -> Course:
        curso.title = titulo
        curso.description = descricao
        curso.workload = carga_horaria
        self.sessao.commit()
        self.sessao.refresh(curso)
        return curso

    def remover(self, curso: Course) -> None:
        self.sessao.delete(curso)
        self.sessao.commit()
