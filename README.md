# pop-documentacao

[![CI](https://github.com/M2-Labor/snippet_pop-documentacao/actions/workflows/ci.yml/badge.svg)](https://github.com/M2-Labor/snippet_pop-documentacao/actions/workflows/ci.yml)

POP (Procedimento Operacional Padrão) em Markdown: gera o documento com seções
obrigatórias, valida consistência e converte os passos em checklist de
treinamento. Cobre "POPs técnicos, manuais, fluxos e documentação de
governança". Stdlib only.

## Como rodar

```bash
python run.py
```

Testes:

```bash
python -m pytest -q --cov=pop --cov-report=term
```

## O que prova

- **Padrão de documento**: 6 seções obrigatórias (Objetivo, Escopo, Responsáveis, Passo a passo, Riscos, Registro)
- Validação detecta seções ausentes antes de publicar
- Extração de passos e geração de **checklist de treinamento** (`- [ ]`)
- Validação de entrada (título/objetivo/passos obrigatórios)
- 9 testes offline

## Output real

```text
$ python run.py
secoes ausentes: []
--- POP ---
# POP — Triagem de chamados internos

## Objetivo
...
## Checklist de treinamento

- [ ] Receber o chamado no portal
- [ ] Classificar área e prioridade
- [ ] Encaminhar para o responsável
```

## Limitação

Não versiona o POP nem aplica aprovação; gera Markdown. Próximo passo: salvar
em `docs/pops/` com numeração e assinatura.

## Estrutura

```text
pop.py        # geração, validação e checklist
run.py        # demo offline
test_pop.py
```
