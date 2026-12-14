---
name: improve
description: Melhora um resultado que já funciona escolhendo a mudança de maior ganho por esforço e medindo antes e depois. Use quando a base está verde e sobra tempo para otimizar.
disable-model-invocation: true
model: sonnet
effort: medium
---

# improve

Argumentos: $ARGUMENTS (opcional: critério alvo e orçamento).

1. Se algum requisito obrigatório falha ou há regressão, corrija isso primeiro e pare aqui.
2. Leia critérios, resultados atuais e evidências. Liste melhorias candidatas com ganho estimado, confiança, risco e esforço total (incluindo integração e teste). Prioridade aproximada: ganho × confiança ÷ minutos.
3. Escolha uma melhoria reversível. Registre a métrica e a linha de base antes de mudar.
4. Execute com `task-cycle`, compare nas mesmas entradas e condições, verifique regressões e peça revisão independente.
5. Mantenha só se a evidência mostrar ganho sem regressão; caso contrário reverta.

Não trate nota estimada como oficial e não acumule funcionalidades para parecer melhor.
