---
name: spike
description: Testa uma hipótese técnica arriscada com um experimento pequeno e descartável antes de se comprometer. Use quando uma API, biblioteca, dataset, algoritmo ou ferramenta pode invalidar o plano.
---

# spike

Argumentos: $ARGUMENTS (hipótese ou risco).

1. Ordene os riscos que invalidariam a entrega e escolha o maior.
2. Escreva hipótese, pergunta, entrada real ou permitida, método, critério objetivo de sucesso, tempo máximo (5 a 10 minutos) e fallback.
3. Rode o experimento mínimo isolado, fora do código principal.
4. Anote comandos, versões, entradas, resultado e limites a partir de `templates/EXPERIMENT.md`.

Saída: VIABLE, VIABLE_WITH_CHANGES ou NOT_VIABLE. Código do spike não entra no produto sem aprovação. Fim do orçamento significa pivotar ou usar o fallback.
