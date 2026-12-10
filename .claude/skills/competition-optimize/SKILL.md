---
name: competition-optimize
description: Otimizar resultado da baseline usando critérios oficiais e comparação medida.
disable-model-invocation: true
---

# competition-optimize

Argumentos: $ARGUMENTS (DEV-n minutos). Leia RUBRIC, RESULTS, RUN, estratégia e evidência atual. Se obrigatório/regressão falhar, priorize correção, não extras. Estime ganhos por critério, confiança, risco e esforço completo (incluindo integração); use docs/LOOPS.md. Escolha uma melhoria aprovada que caiba antes do freeze. Registre métrica/baseline antes. Execute competition-loop na tarefa, compare mesmos inputs e condições, preserve casos reservados, verificar regressões e revisão independente. Mantenha se evidência de benefício e risco aceitável; reverta mudança aprovada se piorar. Não invente métricas/nota. Pare no 195 ou ganho insuficiente.
