---
name: team-sync
description: Sincroniza várias pessoas ou sessões trabalhando no mesmo projeto: estado das tarefas, bloqueios, integração de PRs revisados e repriorização. Use em pontos de controle de trabalho em equipe.
disable-model-invocation: true
model: sonnet
effort: medium
---

# team-sync

Argumentos: $ARGUMENTS (opcional: momento ou marco atual).

1. Leia `TASKS.md`, handoffs, revisões e `git status`/`git log`. Peça a cada dono SHA, estado e bloqueios; arquivos de outros clones não se atualizam sozinhos.
2. Liste: requisitos obrigatórios ainda FAIL ou NOT_VERIFIED, caminho crítico, bloqueios, mudanças de contrato pendentes e riscos.
3. Integre apenas PRs revisados e autorizados, um por vez, e rode `verify-evidence` no SHA integrado. Teste de branch não prova o integrado.
4. Se a integração quebrar, pause merges e volte para a última versão verde com aprovação.
5. Reatribua pessoas ao caminho crítico em vez de abrir trabalho novo. Uma tarefa de implementação ativa por pessoa.
6. Atualize o índice de tarefas e diga os próximos comandos de cada um.

Mantenha a reunião curta. Não espere todos para integrar o que já está pronto.

Estado de trabalho: se o projeto já tem um lugar para planos e decisões, use-o. Caso contrário, use a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.
