---
name: root-cause
description: Investiga a causa raiz de uma falha, corrige com a menor mudança e verifica regressões, com limite de tentativas. Use quando um teste, build ou comportamento falha.
---

# root-cause

Argumentos: $ARGUMENTS (sintoma ou comando que falha).

1. Reproduza com o menor comando possível. Leia erro, log, stack, versões e mudanças recentes.
2. Isole a fronteira que falha. Formule uma hipótese por vez e teste.
3. Aplique a menor correção autorizada. Rode o teste que falhava e as regressões.
4. Não suprima asserção, erro ou checagem de segurança, e não troque de stack por impulso.

Duas tentativas sem sucesso no mesmo problema: pare com BLOCKED, evidências e uma alternativa. Depois de corrigir, volte para revisão.
