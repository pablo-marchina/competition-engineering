# Folha de operação — quatro pessoas / quatro horas

**Objetivo:** atender todos os obrigatórios e maximizar a rubrica com evidências; não maximizar número de skills. T0 é o início real informado pela organização. Se kit, IA, pesquisa ou material prévio não estiverem autorizados, não os utilize. Não tocar no FilasOff congelado. Antes de começar, leia [WORKSPACE](WORKSPACE.md), declare as raízes e confirme regras.

| Min | Dev 1 | Dev 2 | Dev 3 | Dev 4 | Marco |
|---:|---|---|---|---|---|
| 0–10 | start, rubrica | jornada | restrições técnicas | relógio/envio | requisitos |
| 10–25 | domínio/estratégia | benchmark/design | métodos/spike | eval/riscos | solução + fallback |
| 25–40 | contrato, plano | fixture/protótipo | motor independente | testes/ambiente | contrato e donos |
| 40–80 | núcleo | fluxo real | dados/método | smoke/integração | fluxo fino |
| 80–120 | obrigatórios | estados/fluxo | limites/API | regressões | baseline |
| 120–160 | diferencial | refinamento | benchmark | validação | ganho medido |
| 160–195 | estabilidade | UX/demo útil | otimização | candidato/demo | freeze opcionais |
| 195–220 | fix crítico | browser final | regressão | clean run | SHA candidato |
| 220–240 | aprovar | demonstrar | evidências | submeter/recibo | entrega |

## Sete comandos (na sessão Claude, se permitido)
- Líder `/competition-start` (BRIEF/RUN preenchidos).
- Todos em paralelo: `/competition-research DEV-1 domain`, `/competition-research DEV-2 benchmark-design`, `/competition-research DEV-3 methods`, `/competition-research DEV-4 evaluation`.
- Líder `/competition-plan`; aprovar contrato, base e donos, compartilhar e confirmar recebimento.
- Todos `/competition-loop DEV-n Txx 25` (substituir identificação, tarefa e minutos); uma tarefa ativa por pessoa. Pesquisa/PRP/eval/build/review/fix/checkpoint em cada rodada; acionar capacidades pertinentes em paralelo. Se bloqueado por 5 min, avisar; duas tentativas falhas, parar.
- Líder e Dev 4 `/competition-sync 80` (minuto real) em gates e a cada 20–30 min; integração cedo. Se versão vermelha, interromper merges e recuperar.
- Baseline verde e antes de 195: `/competition-optimize DEV-n 15` (escolher melhoria medida). Se baseline incompleta em 120, cortar extras, vídeo e experimentos arriscados.
- `/competition-delivery` (195–240): SHA exato, evidência, revisão humana, enviar cedo, recibo. Nenhuma nova feature opcional.

## Acione somente se contribuir para a rubrica
| Tipo | Rota |
|---|---|
| Algoritmo/judge | ce-algorithm + ce-eval, I/O, oráculo, limites; sem UI |
| Repo existente | ce-context/resume, grafo ou grep, baseline |
| Dados/IA | ce-data-ai, split, métrica, ce-security |
| Integração | ce-reliability, schema, timeout, fallback |
| Web/produto | ce-design + ce-ux-eval, screenshot/browser real |
| Demonstração | ce-demo, gravação/2D primeiro; 3D/vídeo só se setup testado e útil |
| Entrega | ce-release, ce-security, verify/gate ou testes nativos |

## Parada e recuperação
3 min antes de gate: checkpoint/handoff. Não iniciar tarefa fora do escopo ou orçamento. Revisor diferente do dono; não confundir relatório de branch com produto integrado. Sem ferramenta pré-testada, fallback. Sem evidência, NOT_VERIFIED. Relógio humano e canal oficial prevalecem; não perder prazo por gate interno. Referências detalhadas: [RUNBOOK-240](RUNBOOK-240.md), [PROMPTS](PROMPTS.md), [CAPABILITY-ROUTING](CAPABILITY-ROUTING.md), [GATES](GATES.md).
