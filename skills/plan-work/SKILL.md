---
name: plan-work
description: Converte requisitos e pesquisas em decisão, arquitetura, contratos e tarefas com dono e critério de aceite. Use depois do kickoff ou quando um trabalho precisa de plano antes de implementar.
disable-model-invocation: true
model: opus
effort: high
---

# plan-work

Argumentos: $ARGUMENTS (opcional: foco ou prazo).

1. Leia `REQUIREMENTS.md`, pesquisas existentes e restrições. Investigue só lacunas que mudam a decisão (`research`, `spike`).
2. Use `strategy` para comparar 2 ou 3 alternativas e escolher uma com fallback. A escolha final é humana.
3. Use `architecture` para registrar especificação, contratos (interfaces, schemas, exemplos) e decisões. Decisão com trade-off relevante vira ADR a partir de `templates/ADR.md`.
4. Use `test-plan` para definir como cada requisito será verificado antes de construir.
5. Quebre o trabalho em tarefas pequenas a partir de `templates/TASK.md`: dono único, arquivos permitidos, dependências, critério de aceite e comando de verificação. Comece por um fluxo fino de ponta a ponta.
6. Peça revisão do plano em contexto novo (`independent-review PLAN`). Corrija bloqueadores em no máximo duas rodadas.

Saída: `PLAN.md` com decisão e fallback, `TASKS.md` com o índice e um arquivo por tarefa, e o veredito GO, NEEDS_REVISION ou BLOCKED com os próximos comandos por pessoa. Se o tempo for curto, documente o mínimo útil e corte extras.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
