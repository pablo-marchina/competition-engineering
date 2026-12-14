---
name: data-ai
description: Avalia e implementa método de dados, ML ou IA com linha de base, proveniência, separação de conjuntos e avaliação honesta. Use quando a tarefa envolve dataset, modelo, RAG, agente ou LLM.
---

# data-ai

Argumentos: $ARGUMENTS (tarefa).

1. Dados: fonte, licença, schema, tipos e unidades, período, faltantes, duplicados, outliers e dados sensíveis. Separe real, sintético e fixture.
2. Método: compare regra ou heurística, modelo simples e alternativa avançada. Não use IA só por moda; fluxo determinístico para tarefa determinística.
3. Avaliação: separe treino, validação e teste (por tempo ou grupo quando fizer sentido) e nunca ajuste no conjunto reservado.
4. Para LLM e agentes: valide saída estruturada, grounding, ações com efeito, custo, latência e variação com poucas repetições nas mesmas condições.
5. Registre métrica, linha de base, versão do dado e do modelo, semente, resultado e limites.

Acione `security-check` para fronteiras de confiança e `resilience` para dependências externas. O agente `data-reviewer` revisa método e vazamentos.
