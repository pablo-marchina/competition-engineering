---
name: task-cycle
description: Executa uma tarefa do início ao fim em ciclo curto: contexto, teste, implementação, verificação, revisão independente, correção e handoff. Use para cada tarefa de implementação.
disable-model-invocation: true
model: sonnet
effort: medium
---

# task-cycle

Argumentos: $ARGUMENTS (ID da tarefa e, opcionalmente, orçamento em minutos).

Confirme tarefa, dono, branch, base e critério de aceite antes de começar. Carregue só as skills necessárias, uma etapa por vez.

1. Contexto: `context-pack` gera o pacote da tarefa. `research` ou `spike` só se uma lacuna muda a execução.
2. Avaliação primeiro: `test-plan` e teste que falha pelo motivo certo, quando aplicável.
3. Construção: `tdd-slice` para a menor mudança que passa. Ramos conforme o risco: `algorithm`, `data-ai`, `ui-design`, `synthetic-data`, `resilience`, `security-check`.
4. Verificação: `verify-evidence` com os comandos reais do projeto. Falhou, `root-cause`.
5. Revisão: fixe base e head e peça `independent-review` em contexto novo, conformidade antes de qualidade. Sem revisor independente, registre NOT_VERIFIED.
6. Correção: mudança mínima, verificar e revisar de novo. Duas tentativas sem sucesso no mesmo problema, BLOCKED com evidências.
7. Fechamento: `handoff` com resultado por requisito, SHA, revisão e próximo passo. READY_FOR_MERGE só após validação; merge, push e deploy só com autorização humana.

Pare quando surgir mudança de contrato, dependência não resolvida, falta de permissão ou fim do orçamento. Se a sessão recomeçar, use `resume-work`.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
