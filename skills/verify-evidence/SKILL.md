---
name: verify-evidence
description: Roda testes e verificações reais no estado atual do código e registra a evidência com SHA, comando e resultado. Use antes de dizer que algo funciona, antes de revisar e antes de integrar.
---

# verify-evidence

Argumentos: $ARGUMENTS (tarefa, integrado ou final).

1. Descubra os scripts reais da stack (package.json, Makefile, pyproject, CI).
2. Rode os testes direcionados e, conforme o caso, lint, typecheck, build, smoke e E2E.
3. Registre SHA, se a árvore estava suja, comando, código de saída, entrada e saída resumida e limitações.
4. Interface: teste a jornada no navegador, estados e responsividade. Algoritmo: entrada e saída exatas, limites e oráculo.
5. Mapeie cada requisito para PASS, FAIL ou NOT_VERIFIED.

Para a versão final, rode em clone ou worktree limpo do SHA exato que será entregue. Log de outro SHA não prova a versão atual. Sem evidência é NOT_VERIFIED, nunca PASS. Não aprove o próprio trabalho como revisão independente.
