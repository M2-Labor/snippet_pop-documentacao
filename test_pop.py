"""Testes offline de POP e documentação."""

from __future__ import annotations

import pytest

from pop import (
    SECOES_OBRIGATORIAS,
    extrair_passos,
    gerar_checklist,
    gerar_pop,
    validar_pop,
)


def _pop_valido() -> str:
    return gerar_pop(
        titulo="Atender chamado",
        objetivo="Encaminhar chamados.",
        escopo="Todos os chamados.",
        responsaveis=["Suporte"],
        passos=["Abrir", "Classificar", "Fechar"],
        riscos=["Atraso"],
    )


def test_pop_gerado_tem_todas_as_secoes() -> None:
    """POP gerado não tem seções ausentes."""
    assert validar_pop(_pop_valido()) == []


def test_validar_detecta_secoes_ausentes() -> None:
    """Documento incompleto aponta as seções faltantes."""
    assert validar_pop("# POP\n\n## Objetivo\n\nx") == [
        "Escopo",
        "Responsáveis",
        "Passo a passo",
        "Riscos",
        "Registro",
    ]


def test_todas_secoes_obrigatorias_definidas() -> None:
    """A lista tem as 6 seções esperadas."""
    assert len(SECOES_OBRIGATORIAS) == 6


def test_extrair_passos() -> None:
    """Extrai os passos numerados na ordem."""
    assert extrair_passos(_pop_valido()) == ["Abrir", "Classificar", "Fechar"]


def test_extrair_passos_fora_da_secao_ignora() -> None:
    """Lista numerada fora da seção de passos não é capturada."""
    assert extrair_passos("## Objetivo\n\n1. não é passo") == []


def test_checklist_converte_passos() -> None:
    """Checklist usa marcação - [ ]."""
    checklist = gerar_checklist(_pop_valido())
    assert "- [ ] Abrir" in checklist
    assert "- [ ] Classificar" in checklist


def test_checklist_sem_passos() -> None:
    """POP sem passos gera item de aviso."""
    assert "- [ ] sem passos" in gerar_checklist("# POP")


def test_titulo_e_objetivo_obrigatorios() -> None:
    """Título vazio levanta ValueError."""
    with pytest.raises(ValueError, match="título"):
        gerar_pop("", "obj", "", [], ["passo"], [])


def test_pop_sem_passos_invalido() -> None:
    """POP sem passos levanta ValueError."""
    with pytest.raises(ValueError, match="passo"):
        gerar_pop("T", "O", "", [], [], [])
