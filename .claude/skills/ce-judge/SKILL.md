---
name: ce-judge
description: Simular banca ou judge independente a partir da rubrica e versão integrada.
---

# ce-judge

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS. Ler enunciado original, RUBRIC e commit candidato, sem assumir sucesso do implementador. Testar obrigatórios, entradas extremas, regras, falhas externas, I/O, build/execução, UX, segurança e reprodução conforme formato. Separar pontuação estimada de métrica medida. Matriz Rxx/Cxx → evidência → PASS/FAIL/NOT_VERIFIED, perguntas críticas e maiores lacunas. Não inventar testes ocultos nem tentar acessar judge privado. Priorizar bloqueadores; READY/NEEDS_FIXES/BLOCKED. Relatar SHA, comandos e limitações.
