"""POP (Procedimento Operacional Padrão) e documentação de governança.

Gera POP em Markdown com seções obrigatórias, valida a presença das seções e
extrai os passos como checklist de treinamento. Cobre "POPs técnicos, manuais,
fluxos e documentação de governança". Stdlib only.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

SECOES_OBRIGATORIAS = (
    "Objetivo",
    "Escopo",
    "Responsáveis",
    "Passo a passo",
    "Riscos",
    "Registro",
)

_PASSO = re.compile(r"^\s*\d+\.\s+(.+)$")


def gerar_pop(
    titulo: str,
    objetivo: str,
    escopo: str,
    responsaveis: Iterable[str],
    passos: Iterable[str],
    riscos: Iterable[str],
) -> str:
    """Gera um POP em Markdown com as seções obrigatórias.

    Args:
        titulo: Nome do procedimento.
        objetivo: Para que serve o procedimento.
        escopo: Onde/quando se aplica.
        responsaveis: Quem executa e aprova.
        passos: Passos executáveis em ordem.
        riscos: Riscos e mitigação.

    Returns:
        Documento Markdown.

    Raises:
        ValueError: Se título, objetivo ou passos estiverem vazios.
    """
    if not titulo.strip() or not objetivo.strip():
        raise ValueError("título e objetivo não podem ser vazios")
    lista_passos = [p.strip() for p in passos if p.strip()]
    if not lista_passos:
        raise ValueError("POP precisa de pelo menos um passo")

    resp = "\n".join(f"- {r}" for r in responsaveis) or "- não definido"
    riscos_txt = "\n".join(f"- {r}" for r in riscos) or "- não mapeado"
    passos_txt = "\n".join(f"{i}. {p}" for i, p in enumerate(lista_passos, start=1))

    return (
        f"# POP — {titulo.strip()}\n\n"
        f"## Objetivo\n\n{objetivo.strip()}\n\n"
        f"## Escopo\n\n{escopo.strip() or 'não definido'}\n\n"
        f"## Responsáveis\n\n{resp}\n\n"
        f"## Passo a passo\n\n{passos_txt}\n\n"
        f"## Riscos\n\n{riscos_txt}\n\n"
        f"## Registro\n\n- Data: \n- Aprovado por: \n"
    )


def validar_pop(markdown: str) -> list[str]:
    """Verifica se o POP contém todas as seções obrigatórias.

    Args:
        markdown: Documento POP.

    Returns:
        Lista de seções ausentes (vazia = válido).
    """
    presentes = {
        linha[3:].strip() for linha in markdown.splitlines() if linha.startswith("## ")
    }
    return [secao for secao in SECOES_OBRIGATORIAS if secao not in presentes]


def extrair_passos(markdown: str) -> list[str]:
    """Extrai os passos numerados da seção "Passo a passo".

    Args:
        markdown: Documento POP.

    Returns:
        Lista de passos em texto.
    """
    passos: list[str] = []
    dentro = False
    for linha in markdown.splitlines():
        if linha.startswith("## "):
            dentro = linha.strip() == "## Passo a passo"
            continue
        if dentro:
            achado = _PASSO.match(linha)
            if achado:
                passos.append(achado.group(1).strip())
    return passos


def gerar_checklist(markdown: str) -> str:
    """Converte os passos do POP em checklist de treinamento.

    Args:
        markdown: Documento POP.

    Returns:
        Markdown com itens ``- [ ] passo``.
    """
    passos = extrair_passos(markdown)
    linhas = ["# Checklist de treinamento", ""]
    linhas += [f"- [ ] {passo}" for passo in passos] or ["- [ ] sem passos"]
    return "\n".join(linhas) + "\n"
