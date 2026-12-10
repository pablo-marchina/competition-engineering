---
name: competition-loop
description: Executar uma tarefa com pesquisa, contexto, implementação, testes, revisão e handoff em loop limitado.
disable-model-invocation: true
---

# competition-loop

Argumentos: $ARGUMENTS (DEV-n Txx minutos). Confirme tarefa/dono/branch/base/contrato e tempo real informado. Consulte docs/LOOPS.md e docs/TEAM.md. Leia somente os SKILL.md ce-* necessários, explicitamente (todos são comandos manuais; não presumir invocação automática).

1. SELECT: selecionar tarefa autorizada com dependências satisfeitas e maior prioridade. Não duplicar dono.
2. CONTEXT: ce-context → PRP; ce-research/ce-capability apenas lacuna que altera execução; se necessário, spike.
3. EVAL FIRST: ce-eval / testes RED quando aplicável; separar casos reservados.
4. BUILD: ce-build → solução mínima e green; ce-design se UI; ce-demo só se autorizada e baseline protegida.
5. VERIFY: ce-verify e comandos reais; falhou → ce-debug.
6. REVIEW: ce-review spec antes de quality; delegar subagente independente ou colega em sessão nova. Se indisponível, NOT_VERIFIED, solicitar.
7. FIX: reproduzir, alterar mínimo, verificar e re-revisar; após 2 tentativas malsucedidas por problema, BLOCKED.
8. CHECKPOINT: ce-checkpoint, resultado por Rxx, SHA/diff, review, progresso. READY_FOR_MERGE só após validação; solicitar integração humana.

Repetir somente tarefas autorizadas dentro da janela. Interromper para contrato novo, dependência, falta de permissão, bloqueio, orçamento ou freeze. Não invente tempo restante nem execute loop infinito. A cada checkpoint, envie handoff; sem push/merge/deploy sem autorização. Preserve baseline. Se recomeçar sessão, ce-resume. Não faça pesquisa por pesquisar.
