---
name: resume-work
description: Retoma um trabalho interrompido reconstruindo o estado real (git, handoffs, tarefas) sem refazer o que já está pronto. Use ao voltar a um projeto ou depois de limpar o contexto.
---

# resume-work

Argumentos: $ARGUMENTS (tarefa, opcional).

1. Leia as instruções do projeto, requisitos, plano, a tarefa, o último handoff e as revisões relevantes.
2. Inspecione `git status`, `git log` e `git diff`. Sincronize com o remoto só se autorizado.
3. Reconstrua o estado: base e head, versão de contrato, o que está pronto, o que mudou desde a última evidência e o que precisa ser verificado de novo.
4. Retome na etapa certa do `task-cycle` ou peça orientação se o estado divergir do registrado.

Não replaneje tudo e não confie cegamente em memória local ou índice desatualizado. Evidência de SHA antigo não aprova versão nova.
