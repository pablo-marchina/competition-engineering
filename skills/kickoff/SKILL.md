---
name: kickoff
description: Inicia um trabalho novo: entende o pedido, separa requisitos, critérios de aceite, restrições e dúvidas, e propõe as frentes de trabalho. Use no começo de um projeto, case, desafio ou tarefa grande.
disable-model-invocation: true
model: sonnet
effort: high
---

# kickoff

Argumentos: $ARGUMENTS (opcional: caminho do enunciado ou descrição curta do pedido).

Objetivo: transformar um pedido em algo verificável antes de qualquer código.

1. Leia o pedido original (enunciado, issue, e-mail, conversa). Se não houver texto, peça o mínimo indispensável e pare.
2. Registre o texto original sem reescrever em `BRIEF.md` (ou no lugar que o projeto já usa).
3. Extraia, separando o que está escrito do que é inferência:
   - objetivo e público;
   - requisitos numerados `R01`, `R02`... marcados como obrigatório, opcional ou proibido;
   - critérios de aceite ou avaliação `C01`, `C02`... com pesos apenas se forem oficiais;
   - restrições (prazo, stack, dados, permissões, formato de entrega);
   - dúvidas que mudam a solução.
4. Classifique o tipo de trabalho: produto web, algoritmo, dados/IA, repositório existente, documento, pesquisa, case de negócio. Isso decide quais skills entram depois (por exemplo `problem-frame` para case, `algorithm` para problema fechado).
5. Mapeie cada requisito para a evidência que vai provar que foi cumprido (teste, demonstração, documento).
6. Proponha as frentes paralelas possíveis (pesquisa, protótipo, avaliação) e quem faz cada uma, se houver equipe.

Saída: `REQUIREMENTS.md` com a tabela Rxx/Cxx → evidência, a lista de dúvidas e os próximos comandos sugeridos (normalmente `/plan-work`). Não implemente nada nesta etapa e não invente pesos, notas ou regras.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
