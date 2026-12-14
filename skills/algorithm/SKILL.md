---
name: algorithm
description: Projeta e valida algoritmo, parsing ou otimização com especificação formal, oráculo independente, testes de propriedade e limites. Use em problemas fechados com saída exata ou desempenho crítico.
---

# algorithm

Argumentos: $ARGUMENTS (problema).

1. Especifique entrada e saída exatas, limites numéricos, complexidade esperada, overflow, precisão, ordenação e desempates.
2. Escreva uma solução simples e correta como oráculo para entradas pequenas, depois o método otimizado.
3. Compare os dois em entradas geradas com semente registrada; adicione invariantes e casos de borda (vazio, máximo, repetidos, negativos, desconexos).
4. Teste entrada e saída exatamente como serão avaliadas, sem prints de depuração, e meça desempenho nos limites reais.

Registre casos, comandos, tempos e limitações. Não ajuste a solução a testes ocultos. Falhou, `root-cause`.
