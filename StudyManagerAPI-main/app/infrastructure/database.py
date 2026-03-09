from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

URL_BANCO_DADOS = "sqlite:///./studymanager.db"

motor = create_engine(
    URL_BANCO_DADOS,
    connect_args={"check_same_thread": False},
)
FabricaSessao = sessionmaker(autocommit=False, autoflush=False, bind=motor)


class Base(DeclarativeBase):
    pass


def obter_db() -> Generator[Session, None, None]:
    sessao = FabricaSessao()
    try:
        yield sessao
    finally:
        sessao.close()
