---
name: competition-sync
description: Sincronizar as quatro frentes, integrar mudanças autorizadas e ajustar prioridades pela rubrica.
disable-model-invocation: true
---

# competition-sync

Argumento: $ARGUMENTS (minuto real). Líder + Dev 4: consulte RUN, RUBRIC, TASKS, progress, reviews, RESULTS e git status/log; solicite SHA/contrato/evidências de cada dono. Arquivos de clone remoto não atualizam sozinhos; sincronize Git somente autorizado. Liste obrigatórios FAIL/NOT_VERIFIED, riscos, caminho crítico, bloqueios, mudanças de contrato e oportunidades. Integre apenas PRs revisados e autorizados, de forma incremental; execute ce-verify no SHA integrado, compare baseline. Não confunda teste de branch com integrado. Se vermelho, encaminhar dono ou reversão aprovada. Atualize TASKS/RUN/RESULTS e próximos comandos. Gate 80 primeiro fluxo, 120 baseline (cortar extras se não verde), 195 freeze, 220 candidato. Limite reunião 2–3 min, não aguarde todo mundo se tarefa pronta.

V3: reunião de 2 min: verificar WIP, dependências, SHA e contrato, fila de revisão, main verde, riscos; se integração quebrada, pausar merges e recuperar versão conhecida. No gate 80, verificar fluxo fino; 120, matriz de obrigatórios; 195, proteção da baseline. Reatribuir pessoas a caminho crítico, não iniciar mais WIP. Revisão de versão e gate local conforme docs/GATES.md quando pertinente.

**Workspace e evidência:** use `docs/WORKSPACE.md`. Identifique KIT_ROOT e PRODUCT_ROOT antes de acessar código; Git/branch/SHA referem-se ao produto. Estado de coordenação e logs ficam no kit ou canal autorizado. Se estiverem no mesmo repo, não faça commit de aprovação após congelar o SHA: registre no PR/ledger local. Se produto separado, `verify`/`gate` aceitam `--repo` (config de candidato rastreada no produto); se não autorizado, use verificação nativa e matriz manual. Não copie o kit ao produto por conveniência.
