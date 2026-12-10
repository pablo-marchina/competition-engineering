---
name: ce-resume
description: Retomar sessão com contexto atualizado sem refazer tarefas prontas.
---

# ce-resume

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS (DEV-n Txx). Ler AGENTS, BRIEF, RUN, RUBRIC, SPEC, CONTRACTS, TASK, PRP, progress/reviews relevantes. Inspecionar git status/log/diff; sincronização de remoto só autorizada. Reconstruir estado real e confirmar base/head e versão contrato; identificar quais evidências continuam válidas e quais precisam repetir. Não replanejar tudo, não confiar cegamente em memória local ou índice desatualizado. Retomar etapa correta do competition-loop ou pedir autorização se estado divergir. Após checkpoint, /compact ou /clear conforme necessário.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
