---
name: architecture
description: Define especificação, arquitetura, contratos entre módulos e decisões técnicas justificadas. Use quando a solução escolhida precisa de estrutura, interfaces ou divisão entre pessoas.
---

# architecture

Argumentos: $ARGUMENTS (opcional: parte do sistema).

1. A partir da estratégia aprovada, escreva a especificação com níveis: base (todos os obrigatórios), competitiva e extra. Inclua fluxos, requisitos e o que está fora do escopo.
2. Compare arquiteturas e stack conhecida por aderência, velocidade, simplicidade, segurança, testabilidade, dados, desempenho, paralelismo e deploy.
3. Documente: visão de componentes em poucas caixas, modelo de dados, contratos tipados ou com exemplos, erros, versionamento, donos de módulo, observabilidade mínima e fallback.
4. Para algoritmos, a arquitetura pode ser só entrada, saída, invariantes, método, complexidade e harness de teste. Não force interface.
5. Registre decisões em `DECISIONS.md`; trade-off relevante vira ADR.

Contrato não muda sem decisão explícita do dono e aviso aos consumidores. Peça revisão independente (agente `architect`) antes de aprovar.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
