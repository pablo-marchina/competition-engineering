---
name: ce-checkpoint
description: Salvar estado e handoff reproduzível antes de compactar, trocar tarefa ou integrar.
---

# ce-checkpoint

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS (DEV-n Txx). Registrar branch, base/head SHA, diff/arquivos, contrato, Rxx e resultados reais, comandos, revisões independentes, decisões, bloqueios, tentativas, dependências, próximo passo. Atualize task e progress do dono; leader atualiza índice. Handoff compacto docs/TEAM; READY_FOR_MERGE somente se critérios/revisões aprovados, caso contrário BLOCKED/NEEDS_FIXES. Se dirty, identificar patch ainda não commitado; não dizer SHA como versão testada se diferenças. Preparar commit/PR para aprovação humana. Salvar antes de /compact ou /clear; compartilhar por Git autorizado ou chat de equipe. Não commitar segredo.
