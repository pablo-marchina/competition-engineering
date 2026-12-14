---
name: readme
description: Escreve ou revisa o README de um produto ou projeto entregue: problema, solução, impacto, link, como rodar, prints e limitações, tudo conferido no código. Use ao documentar um projeto para outras pessoas.
---

# readme

Argumentos: $ARGUMENTS (rascunho ou final).

Leia o pedido, o enquadramento do problema, resultados, o manifesto do projeto (package.json ou equivalente) e a estrutura real de pastas. Não descreva funcionalidade que não existe no commit atual: confira no código ou rodando.

Estrutura sugerida, com frases curtas e linguagem simples:
1. Nome e uma frase dizendo o que resolve e para quem.
2. Link verificado, se houver. Credencial só de conta fictícia e isolada.
3. O problema, citando os dados do pedido.
4. A solução: fluxo principal em 3 a 5 passos e 1 a 3 prints reais.
5. Impacto: a métrica e o resultado, dizendo se foi medido, calculado ou estimado.
6. Como funciona: stack, arquitetura em poucas linhas e decisões relevantes.
7. Como rodar: pré-requisitos e comandos testados (instalar, configurar `.env` a partir de `.env.example`, rodar, testar).
8. Limitações e próximos passos: mocks, dados sintéticos e o que ficou fora.
9. Equipe ou autores.

Antes de dar por pronto: rode os comandos da seção 7 num clone limpo, abra todos os links e confira que não há segredo, token ou dado pessoal. Adapte a estrutura se o formato pedido for outro. Retorne o diff e o que não pôde ser verificado.
