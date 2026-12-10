---
name: ce-verify
description: Executar testes e verificações reais no estado atual e registrar evidência.
disable-model-invocation: true
---

# ce-verify

Argumentos: $ARGUMENTS (Txx ou integrated/final). Descobrir scripts reais da stack. Rodar direcionados, lint/typecheck/build/smoke/E2E conforme requisitos. Se checks.json autorizado, usar `python scripts/kit.py verify --config .engineering/checks.json --task Txx --budget 120` ajustando ID e segundos. Registrar SHA e working tree, comando/exit code, entrada, saída/limitações sanitizadas. Browser se UI: testar jornada, estados e responsividade; algoritmo: I/O, limites e stress/oráculo. Mapear Rxx PASS/FAIL/NOT_VERIFIED; logs de outro SHA não comprovam candidato atual. Nunca usar resultado de unittest do kit como evidência de produto. Não aprovar próprio trabalho como independente.
