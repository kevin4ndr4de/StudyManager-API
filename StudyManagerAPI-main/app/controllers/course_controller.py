from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from app.core.responses import resposta_sucesso
from app.infrastructure.database import obter_db
from app.schemas.course import CourseCreate, CourseResponse, CourseUpdate
from app.usecases.course_usecase import CasoDeUsoCurso

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("", status_code=status.HTTP_201_CREATED)
def criar_curso(dados_curso: CourseCreate, sessao: Session = Depends(obter_db)) -> dict:
    curso = CasoDeUsoCurso(sessao).criar_curso(dados_curso)
    return resposta_sucesso(
        mensagem="Course created successfully",
        dados=CourseResponse.model_validate(curso).model_dump(mode="json"),
    )


@router.get("", status_code=status.HTTP_200_OK)
def listar_cursos(sessao: Session = Depends(obter_db)) -> dict:
    cursos = CasoDeUsoCurso(sessao).listar_cursos()
    return resposta_sucesso(
        mensagem="Courses listed successfully",
        dados=[CourseResponse.model_validate(curso).model_dump(mode="json") for curso in cursos],
    )


@router.get("/{course_id}", status_code=status.HTTP_200_OK)
def obter_curso(course_id: int = Path(..., gt=0), sessao: Session = Depends(obter_db)) -> dict:
    curso = CasoDeUsoCurso(sessao).obter_curso(course_id)
    return resposta_sucesso(
        mensagem="Course found successfully",
        dados=CourseResponse.model_validate(curso).model_dump(mode="json"),
    )


@router.put("/{course_id}", status_code=status.HTTP_200_OK)
def atualizar_curso(
    dados_curso: CourseUpdate,
    course_id: int = Path(..., gt=0),
    sessao: Session = Depends(obter_db),
) -> dict:
    curso = CasoDeUsoCurso(sessao).atualizar_curso(course_id, dados_curso)
    return resposta_sucesso(
        mensagem="Course updated successfully",
        dados=CourseResponse.model_validate(curso).model_dump(mode="json"),
    )


@router.delete("/{course_id}", status_code=status.HTTP_200_OK)
def remover_curso(course_id: int = Path(..., gt=0), sessao: Session = Depends(obter_db)) -> dict:
    CasoDeUsoCurso(sessao).remover_curso(course_id)
    return resposta_sucesso(mensagem="Course deleted successfully", dados=None)
