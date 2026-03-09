from typing import Any


def montar_resposta(sucesso: bool, mensagem: str, dados: Any = None) -> dict[str, Any]:
    return {
        "success": sucesso,
        "message": mensagem,
        "data": dados,
    }


def resposta_sucesso(mensagem: str, dados: Any = None) -> dict[str, Any]:
    return montar_resposta(sucesso=True, mensagem=mensagem, dados=dados)


def resposta_erro(mensagem: str, dados: Any = None) -> dict[str, Any]:
    return montar_resposta(sucesso=False, mensagem=mensagem, dados=dados)
