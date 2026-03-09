from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.course import Course
from app.entities.enrollment import Enrollment


class RepositorioMatricula:
    def __init__(self, sessao: Session) -> None:
        self.sessao = sessao

    def criar(self, id_usuario: int, id_curso: int) -> Enrollment:
        matricula = Enrollment(user_id=id_usuario, course_id=id_curso)
        self.sessao.add(matricula)
        self.sessao.commit()
        self.sessao.refresh(matricula)
        return matricula

    def obter_por_usuario_e_curso(self, id_usuario: int, id_curso: int) -> Enrollment | None:
        consulta = select(Enrollment).where(
            Enrollment.user_id == id_usuario,
            Enrollment.course_id == id_curso,
        )
        return self.sessao.scalars(consulta).first()

    def listar_cursos_por_usuario(self, id_usuario: int) -> list[Course]:
        consulta = (
            select(Course)
            .join(Enrollment, Enrollment.course_id == Course.id)
            .where(Enrollment.user_id == id_usuario)
            .order_by(Course.id)
        )
        return list(self.sessao.scalars(consulta).all())
