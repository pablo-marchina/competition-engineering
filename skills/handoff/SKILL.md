---
name: handoff
description: Salva um checkpoint reproduzível do trabalho: branch, SHA, diff, resultados, revisões, decisões, bloqueios e próximo passo. Use antes de compactar o contexto, trocar de tarefa, passar trabalho a outra pessoa ou integrar.
---

# handoff

Argumentos: $ARGUMENTS (tarefa).

Registre a partir de `templates/HANDOFF.md`: branch, base e head, arquivos alterados, contrato, requisitos e resultados reais, comandos, revisões, decisões, bloqueios, tentativas, dependências e próximo passo.

- Estado READY_FOR_MERGE só se critérios e revisões passaram; senão NEEDS_FIXES ou BLOCKED.
- Árvore suja: diga quais mudanças ainda não estão commitadas; não apresente o SHA como versão testada.
- Compartilhe pelo PR, pelo canal da equipe ou por commit autorizado. Nunca inclua segredos.

Formato curto para chat ou PR:
```
TAREFA | ESTADO | base abc123 | head def456
R01: PASS (comando, resultado) | R02: NOT_VERIFIED (motivo)
Revisão: conformidade PASS (quem, SHA); qualidade PASS (quem, SHA)
Bloqueios: ... | Próximo: ...
```
