from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from app.core.responses import resposta_sucesso
from app.infrastructure.database import obter_db
from app.schemas.course import CourseResponse
from app.schemas.enrollment import EnrollmentCreate, EnrollmentResponse
from app.schemas.user import UserResponse
from app.usecases.enrollment_usecase import CasoDeUsoMatricula

router = APIRouter(tags=["Enrollments"])


@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def criar_matricula(dados_matricula: EnrollmentCreate, sessao: Session = Depends(obter_db)) -> dict:
    matricula = CasoDeUsoMatricula(sessao).criar_matricula(dados_matricula)
    return resposta_sucesso(
        mensagem="Enrollment created successfully",
        dados=EnrollmentResponse.model_validate(matricula).model_dump(mode="json"),
    )


@router.get("/users/{user_id}/courses", status_code=status.HTTP_200_OK)
def obter_cursos_do_usuario(user_id: int = Path(..., gt=0), sessao: Session = Depends(obter_db)) -> dict:
    usuario, cursos = CasoDeUsoMatricula(sessao).obter_cursos_do_usuario(user_id)
    return resposta_sucesso(
        mensagem="User courses retrieved successfully",
        dados={
            "user": UserResponse.model_validate(usuario).model_dump(mode="json"),
            "courses": [CourseResponse.model_validate(curso).model_dump(mode="json") for curso in cursos],
        },
    )
