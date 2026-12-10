---
name: ce-verify
description: Executar testes e verificações reais no estado atual e registrar evidência.
---

# ce-verify

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS (Txx ou integrated/final). Descobrir scripts reais da stack. Rodar direcionados, lint/typecheck/build/smoke/E2E conforme requisitos. Se checks.json autorizado, usar `python scripts/kit.py verify --config .engineering/checks.json --task Txx --budget 120` ajustando ID e segundos. Registrar SHA e working tree, comando/exit code, entrada, saída/limitações sanitizadas. Browser se UI: testar jornada, estados e responsividade; algoritmo: I/O, limites e stress/oráculo. Mapear Rxx PASS/FAIL/NOT_VERIFIED; logs de outro SHA não comprovam candidato atual. Nunca usar resultado de unittest do kit como evidência de produto. Não aprovar próprio trabalho como independente.

Para candidato final, rode `python scripts/kit.py verify --config .engineering/checks.json --task final --budget 120 --candidate-sha SHA_COMPLETO` em clone/worktree limpo; SHA deve ser o commit realmente submetido. Qualquer árvore suja ou alteração durante verificação invalida a confirmação de candidato. Configure comandos do produto, não os do kit.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
