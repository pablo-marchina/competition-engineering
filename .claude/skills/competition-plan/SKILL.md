---
name: competition-plan
description: Convergir pesquisas, validar hipóteses, consolidar especificação, arquitetura, avaliações e plano.
disable-model-invocation: true
---

# competition-plan

Líder lê CHALLENGE, RUBRIC, relatórios research e relógio. Execute ce-strategy e ce-spike; escolha solução e fallback em STRATEGY com aprovação humana. Não bloqueie atividades independentes. Aplique ce-architecture e ce-eval; atualize SPEC, ARCHITECTURE, CONTRACTS, DESIGN (Dev 2), EVALS (Dev 4), DECISIONS e EXECUTION. Divida quatro frentes por módulo/fatia/problema/experimento, priorize caminho crítico, dono único de arquivos, baseline até 120. Crie TASKS e tasks/Txx.md usando template. Solicite ce-review de PLANO em contexto independente (reviewer recebe brief, rubrica e artefatos); corrija bloqueadores, no máximo duas rodadas; aprovar contrato e base SHA humana até 40 min. Se tempo apertado, documente mínimo útil e corte extras; não gastar 72 min planejando. Compartilhe via Git/PR autorizado. Retorne GO/NEEDS_REVISION/BLOCKED e próximos comandos por dono.

Faça revisão cruzada SPEC → CONTRACTS → TASKS → EVALS e volte ao documento dono da decisão se houver conflito (não “corrigir” apenas o código). Teste se a tarefa tem arquivos exatos, comando de verificação com resultado esperado, requisito e dono. Se a baseline já existir, registre somente lacunas e mudanças; não reescreva a especificação inteira.

V3: escolha primeiro fluxo fino ponta a ponta, com comando run/test e smoke. Registre hipóteses que podem mudar a decisão em RISKS.md e experimentos em templates/EXPERIMENT.md. Se algoritmo, acione ce-algorithm; se dados/IA, ce-data-ai; se API/deploy, ce-reliability; se extensão/dado sensível, ce-security. Limite WIP a uma tarefa implementadora por humano, PRs pequenos, contrato com fixture/schema. Dev 4 define conjunto completo de Rxx para gate e plano de evidência; sem duplicar documentos. Leia docs/PLAYBOOK-ADJACENTE.md por necessidade.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
