---
name: context-pack
description: Monta o pacote de contexto de uma tarefa: arquivos, símbolos, padrões, versões, comandos e plano, sem carregar o repositório inteiro. Use antes de implementar em código que você ainda não domina.
---

# context-pack

Argumentos: $ARGUMENTS (ID ou descrição da tarefa).

1. Leia a tarefa, requisitos, contratos e `git status`/`git log` recentes.
2. Mapeie caminhos, símbolos, pontos de entrada, testes e scripts reais. Delegue buscas amplas ao agente `explorer`.
3. Busque documentação da versão instalada das dependências que a tarefa toca.
4. Registre o comando para rodar e testar e o mapa de módulos envolvidos.

Saída: pacote a partir de `templates/PRP.md` com objetivo, arquivos permitidos, dependências, padrões a seguir, plano mínimo, testes esperados, riscos e condição de saída. Índices e memórias locais ajudam, mas a fonte de verdade é o código no SHA atual. Não implemente ainda.
