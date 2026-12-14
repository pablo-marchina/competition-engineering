---
name: problem-frame
description: Enquadra um problema aberto de negócio, produto ou impacto: dor, afetados, dados, soluções candidatas, métrica de impacto e escolha. Use quando o pedido é um case e não uma especificação fechada.
---

# problem-frame

Argumentos: $ARGUMENTS (opcional: pergunta específica).

Separe sempre o que está no pedido do que é hipótese.

1. Dor: o problema concreto em uma frase e a evidência que o pedido traz (números, relatos, dados).
2. Afetados: quem sofre, quem decide, quem paga e quem usa. Escolha um usuário principal.
3. Dados e restrições: o que existe, o que é proibido (dados pessoais reais, por exemplo) e limites técnicos ou de prazo.
4. Soluções candidatas: 2 ou 3 materialmente diferentes (conservadora, equilibrada, ambiciosa). Para cada uma: o que o usuário faz, o que o sistema faz, o que dá para demonstrar funcionando, esforço e maior risco.
5. Impacto: uma métrica antes e depois por alternativa, dizendo se será medida, calculada ou estimada. Nunca apresente estimativa como medida.
6. Escolha: recomendação e fallback ligados aos critérios de avaliação, e o que fica fora do escopo.

Grave em no máximo uma página (`PLAN.md` ou equivalente). A decisão é humana; não comece a implementar. A frase de dor, o usuário principal e a métrica serão reutilizados por `readme` e `demo`.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
