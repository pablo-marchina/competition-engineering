---
name: tdd-slice
description: Implementa a menor fatia de uma tarefa com teste primeiro, respeitando contratos e padrões do projeto. Use para escrever código de uma tarefa já definida.
---

# tdd-slice

Argumentos: $ARGUMENTS (tarefa).

1. Leia o pacote de contexto, o escopo e a branch. Inspecione o código antes de editar.
2. Vermelho, verde, refatoração mínima quando aplicável. Cada mudança ligada a um requisito.
3. Siga padrões e bibliotecas que o projeto já usa. Não crie abstrações ou serviços desnecessários.
4. Trate entrada inválida, timeout e falhas conforme o contrato. Mocks e dados falsos ficam identificados.
5. Não edite módulos de outro dono nem contratos sem aprovação.

Saída: READY_FOR_REVIEW, BLOCKED ou INCOMPLETE, com diff, comandos executados e resultado real.
