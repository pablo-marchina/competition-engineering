---
name: independent-review
description: Revisão independente em duas etapas, conformidade com os requisitos e depois qualidade do código, ou crítica de um plano. Use antes de integrar um PR ou aprovar um plano.
---

# independent-review

Argumentos: $ARGUMENTS (tarefa com BASE e HEAD, número de PR, ou PLAN).

Quem revisa não pode ser quem implementou: use outra pessoa, sessão nova ou subagente. Entregue um pacote mínimo: requisito original, contrato, base e head, diff real, comandos e resultados. Não ancore o revisor na conclusão do implementador.

- PLAN: requisitos ausentes, decisões não validadas, caminho crítico, conflitos, riscos e falta de avaliação; pré-mortem e GO, NEEDS_REVISION ou BLOCKED. Agente sugerido: `architect`.
- Código, etapa 1: o agente `spec-reviewer` compara cada requisito com código e evidência (PASS, FAIL, NOT_VERIFIED).
- Código, etapa 2, só se a etapa 1 passou: o agente `code-reviewer` avalia lógica, segurança, regressões, desempenho e simplicidade.

Classifique achados como CRITICAL, IMPORTANT ou MINOR com arquivo e linha, evidência e correção. Ignore preferências cosméticas. Use `templates/REVIEW.md`. Agentes de revisão são somente leitura: testes são executados pela sessão principal em clone limpo do HEAD. Após correção, revise de novo no SHA novo. Duas rodadas sem convergir, BLOCKED.
