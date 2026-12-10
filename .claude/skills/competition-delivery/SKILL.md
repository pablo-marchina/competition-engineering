---
name: competition-delivery
description: Verificar versão candidata, realizar julgamento adversarial e preparar submissão.
disable-model-invocation: true
---

# competition-delivery

Dev 4 com líder: leia RUN, BRIEF, RUBRIC, SPEC, RESULTS, DEMO, DELIVERY. Aplique ce-judge, ce-verify e ce-demo se pertinente; congelar extras. Validar SHA final e ambiente limpo (clone isolado), comandos reais, formato de saída, instalação, build, teste, smoke/E2E, licenças, segredo, links e documentação. Classificar todos os obrigatórios PASS/FAIL/NOT_VERIFIED. Correções críticas autorizadas exigem nova validação. Preparar demonstração real, limites e fallback; nunca apresentar mock como produto real. Atualizar DELIVERY e evidências sanitizadas. Retorne READY_FOR_SUBMISSION/BLOCKED. Se pendências, informe explicitamente ao líder para decisão dentro do prazo; não alegue pronto. Submissão humana no canal oficial, confirmar recibo e horário. Não faça ações externas sem autorização.

Na validação final, use `--candidate-sha` com o SHA completo de 40 ou 64 caracteres e produto em working tree limpo. Confira `candidate_status` e `command_status` do relatório; ambos devem PASS quando esse executor for utilizado. Isso não substitui a matriz de aceitação independente. Se o formato não usar Git/CLI, registre alternativa exigida pela organização.

V3: aplicar ce-release e ce-security quando pertinentes. O gate local opcional exige conjunto completo de Rxx confirmado, evidência no SHA e revisão por outro integrante (docs/GATES.md). PASS estrutural não substitui revisão humana. Submeter cedo e confirmar recibo; não perder prazo por gate interno. Se correção alterar SHA, repetir evidências afetadas e clean run. Backup permitido, sem dados sensíveis.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
