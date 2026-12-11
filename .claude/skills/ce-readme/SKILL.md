---
name: ce-readme
description: Escrever ou revisar o README do produto entregue, que é o principal texto lido pelo júri — problema, solução, impacto, URL, como rodar, prints e limitações.
---

# ce-readme

Argumentos: $ARGUMENTS (opcional: rascunho ou final). Use a partir do primeiro deploy (rascunho, por volta de T+80) e de novo antes do freeze (final, até T+195). Trabalha no README.md do PRODUCT_ROOT, nunca no do kit.

Leia BRIEF.md, .engineering/STRATEGY.md (dor, usuário e métrica vindos de ce-case-frame), RUBRIC.md, RESULTS.md, DELIVERY.md, o package.json ou equivalente e a estrutura real de pastas. Não descreva funcionalidade que não existe no commit atual: confira no código ou rodando.

Estrutura, nesta ordem, com frases curtas e linguagem simples:
1. Nome e uma frase dizendo o que o produto resolve e para quem.
2. Link da demo no ar (URL de produção) e, se houver, credencial de teste com dados fictícios.
3. O problema: a dor do case e quem é afetado, citando os dados do enunciado.
4. A solução: o fluxo principal em 3 a 5 passos do ponto de vista do usuário, com 1 a 3 prints reais (salvar em docs/ ou public/ do produto).
5. Impacto: a métrica escolhida e o resultado, dizendo se foi medido, calculado ou estimado.
6. Como funciona: stack, arquitetura em poucas linhas (um diagrama Mermaid só se ajudar) e decisões técnicas relevantes.
7. Como rodar localmente: pré-requisitos, comandos exatos testados (instalar, configurar .env a partir de .env.example sem segredos, rodar, testar).
8. Limitações e próximos passos: o que é mock ou dado sintético, o que ficou fora do escopo.
9. Equipe.

Antes de dar por pronto: rode os comandos da seção 7 num clone limpo ou peça a outro integrante; abra todos os links; confira que não há segredo, token ou dado pessoal real. Se a organização pedir outro formato de entrega, adapte a estrutura ao que foi pedido. Retorne o diff do README e a lista do que não pôde ser verificado.
