---
name: new-skill
description: Cria ou altera uma skill ou agente neste repositório seguindo as convenções, atualiza o catálogo do README e roda a checagem. Use quando alguém quer adicionar ou mudar uma skill do skill set.
---

# new-skill

Argumentos: $ARGUMENTS (nome e objetivo da skill).

1. Confira no README se já existe skill parecida; prefira melhorar a existente a duplicar.
2. Nome em kebab-case, curto e sem colidir com comandos nativos do Claude Code (por exemplo `review`, `init`, `security-review`, `loop`).
3. Crie `skills/<nome>/SKILL.md` com frontmatter `name` (igual à pasta) e `description` que diga o que faz e quando usar, em até 1024 caracteres. Fluxos longos que só devem rodar quando a pessoa pede levam `disable-model-invocation: true`.
4. Corpo curto e acionável: argumentos, passos, saída e limites. Material longo vai em arquivos ao lado (`templates/`, `reference.md`) e é citado pelo caminho relativo.
5. Para agentes: `agents/<nome>.md` com `name`, `description`, `tools`, `model` e `effort`.
6. Adicione uma linha na tabela certa do README (nome com link, o que faz, quando usar).
7. Rode `python3 scripts/check.py` e os testes. Teste a skill com um prompt que deve acionar e outro que não deve.

Abra o PR com o que mudou e o resultado dos testes.
