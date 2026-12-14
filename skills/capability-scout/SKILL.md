---
name: capability-scout
description: Encontra, audita e testa skills, MCPs, plugins ou ferramentas para uma necessidade concreta antes de adotar. Use quando falta uma capacidade e alguém sugere instalar algo.
---

# capability-scout

Argumentos: $ARGUMENTS (necessidade).

1. Descreva a lacuna e o impacto no resultado. Confira primeiro o que já está instalado e as skills deste repositório.
2. Busque até 3 candidatas (catálogo em https://github.com/pablo-marchina/competition-engineering/blob/main/docs/TOOLS.md, skills.sh, repositórios oficiais).
3. Audite cada uma: fonte, autor, licença, versão ou commit, scripts, dependências, permissões, destinos de dados, custo de contexto e redundância. Use `security-check` para o risco.
4. Teste em ambiente isolado com pelo menos três prompts representativos, incluindo um caso que não deveria acionar a skill, com e sem a ferramenta, mesmo modelo e entrada.
5. Registre resultado, versão fixada e fallback.

Sem instalação automática e sem bypass de permissões. Se a candidata for boa e genérica, proponha adicioná-la ou adaptá-la aqui com `new-skill`.
