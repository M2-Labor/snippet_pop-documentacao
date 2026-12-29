"""Demo offline de geração/validação de POP.

Uso::

    python run.py
"""

from __future__ import annotations

from pop import gerar_checklist, gerar_pop, validar_pop


def main() -> int:
    """Executa a demo e imprime o POP e o checklist.

    Returns:
        ``0`` em sucesso.
    """
    pop = gerar_pop(
        titulo="Triagem de chamados internos",
        objetivo="Garantir que todo chamado seja classificado e encaminhado à área correta.",
        escopo="Chamados abertos por qualquer departamento.",
        responsaveis=["Analista de suporte", "Gestor de IP&D"],
        passos=[
            "Receber o chamado no portal",
            "Classificar área e prioridade",
            "Encaminhar para o responsável",
        ],
        riscos=["Classificação incorreta atrasa o SLA"],
    )
    print("secoes ausentes:", validar_pop(pop))
    print("--- POP ---")
    print(pop)
    print("--- checklist ---")
    print(gerar_checklist(pop), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
