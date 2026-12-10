# Folha rápida — 4 pessoas / 240 minutos
**Antes:** somente em repo de treino. `python scripts/kit.py doctor`, `python -m unittest discover -s tests -v`, Claude autenticado, 1 sessão por pessoa, smoke das ferramentas necessárias. Ler SETUP, READINESS e decidir perfil. Não tocar no FilasOff congelado. No dia: seguir regras; se kit/IA/material prévio proibido, não usar.

| Min | Dev 1 — núcleo | Dev 2 — design | Dev 3 — método | Dev 4 — avaliação |
|---|---|---|---|---|
| 0–10 | start, regras, rubrica | jornada, ler brief | formato/dados | relógio, submissão |
| 10–25 | research domain e convergir | research benchmark-design | research methods e spike | research evaluation e ambiente |
| 25–40 | plan, contrato, base e tarefas | protótipo/fixture | método e parte independente | teste de aceitação |
| 40–80 | primeira fatia real | fluxo real | motor/dados | smoke, integração |
| 80–120 | obrigatórios | estados e fluxos | limites/falhas | regressão, evidências |
| 120–195 | diferenciais medidos | design loop | performance | avaliação/demo se útil |
| 195–220 | fix crítico | browser final | regressão | candidato/reprodução |
| 220–240 | aprovar SHA | demo | evidências | enviar cedo/recibo |

1. líder preenche BRIEF/RUN com regras e T0 oficial. `/competition-start`.
2. Cada pessoa: `/competition-research DEV-1 domain` (troque por DEV-2 benchmark-design, DEV-3 methods, DEV-4 evaluation). Compartilhe descobertas curtas. Líder `/competition-plan`; valide contrato e divisão, não espere docs perfeitos.
3. Cada pessoa: `/competition-loop DEV-n Txx 25` (substituir valores); uma tarefa por vez. Skills especializadas conforme tarefa. Ao bloquear >5 min, avisar; duas tentativas falhas por causa, parar. Handoff pequeno e revisão cruzada. `round` indica orçamento; relógio humano manda.
4. Líder/Dev 4: `/competition-sync 80` (minuto real) a cada 20–30 min e gate. Se baseline não verde no 120, cortar extras. Integre cedo. Sem mudanças unilaterais de contrato.
5. Baseline verde: `/competition-optimize DEV-n 15` (até 195). Medir antes/depois. Depois do freeze, só correções críticas.
6. `/competition-delivery`. Clean run e SHA; verify/gate se autorizado. Revisão humana de obrigatórios, envio no canal oficial, recibo. Nunca perder prazo por ferramenta interna.

## Se o desafio mudar de tipo
Algoritmo: ce-algorithm, I/O, oráculo, limites, sem UI. Repo existente: ce-context, mapa, testes baseline, não reescrever. Dados/IA: ce-data-ai, evals e segurança. API: ce-reliability e contrato. Produto web: ce-design + ce-ux-eval. Release: ce-release. Ferramentas externas somente se permitidas e pré-testadas. Vídeo/3D apenas se explica valor e baseline protegida. Se faltar internet/modelo, use alternativa local permitida ou trabalho manual.

Ver [GATES](GATES.md) para comandos, [PLAYBOOK](PLAYBOOK-ADJACENTE.md) para rotas. Esta folha não substitui enunciado/regulamento.

**Antes de qualquer loop:** escolha modo em [WORKSPACE](WORKSPACE.md) e declare as duas raízes. Confirme que todos receberam a mesma versão do contrato e base do produto; se não, não execute código dependente. Use [CARD-240](CARD-240.md) como folha única da equipe.
