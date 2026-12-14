---
name: test-plan
description: Desenha como provar que algo funciona antes de construir: métricas, oráculo, linha de base, casos positivos, negativos e limites, e o primeiro teste que falha. Use antes de implementar ou otimizar.
---

# test-plan

Argumentos: $ARGUMENTS (tarefa ou escopo).

1. A partir dos requisitos, defina o que medir, entradas e saídas, oráculo e linha de base.
2. Liste casos positivos, negativos, limites, falhas de dependência, concorrência e segurança que se aplicam.
3. Separe casos de desenvolvimento de casos reservados para avaliação final.
4. Se a tarefa permitir, escreva o teste executável e confirme que ele falha pelo motivo certo. Se não for automatizável, escreva uma verificação manual objetiva.

Para algoritmos use `algorithm`; para dados e IA use `data-ai`. Não adote ferramenta nova se testes simples bastam. Nunca mude o resultado esperado para acomodar a implementação. O agente `test-designer` ajuda em contexto independente.
