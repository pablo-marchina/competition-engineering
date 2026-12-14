---
name: ui-design
description: Define direção visual, tokens e componentes e implementa a jornada principal de uma interface, validando no navegador real. Use quando a interface importa para o resultado.
---

# ui-design

Argumentos: $ARGUMENTS (jornada ou tela).

1. Escolha a jornada crítica: tarefa do usuário, entrada, ação principal, resposta e recuperação de erro.
2. Colete 3 a 5 referências reais e extraia padrões, sem copiar marca ou assets.
3. Fixe uma direção única: tokens (cor, tipo, espaço) e componentes, registrados em `DESIGN.md`. Prefira a biblioteca que o projeto já usa.
4. Implemente uma fatia funcional, com mocks rotulados enquanto a API não existir.
5. Abra no navegador: teclado, foco, contraste, responsividade, estados de carregando, vazio e erro, console. Capture antes e depois no mesmo viewport.
6. Peça crítica ao agente `visual-reviewer` com screenshots reais e use `ux-eval` para a avaliação; corrija e revalide em no máximo duas rodadas.

Funcionalidade vem antes de decoração. Respeite reduced motion e registre licenças de fontes e imagens.
