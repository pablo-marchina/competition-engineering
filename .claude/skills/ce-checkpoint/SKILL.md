---
name: ce-checkpoint
description: Salvar estado e handoff reproduzível antes de compactar, trocar tarefa ou integrar.
---

# ce-checkpoint

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS (DEV-n Txx). Registrar branch, base/head SHA, diff/arquivos, contrato, Rxx e resultados reais, comandos, revisões independentes, decisões, bloqueios, tentativas, dependências, próximo passo. Atualize task e progress do dono; leader atualiza índice. Handoff compacto docs/TEAM; READY_FOR_MERGE somente se critérios/revisões aprovados, caso contrário BLOCKED/NEEDS_FIXES. Se dirty, identificar patch ainda não commitado; não dizer SHA como versão testada se diferenças. Preparar commit/PR para aprovação humana. Salvar antes de /compact ou /clear; compartilhar por Git autorizado ou chat de equipe. Não commitar segredo.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
