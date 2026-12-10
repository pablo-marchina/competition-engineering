# Validação do pacote
Executado no ambiente de geração (Python 3.13.5, Linux):
- `python scripts/kit.py doctor` — estrutura PASS, 25 skills e 14 subagentes.
- `python -m unittest discover -s tests -v` — 5 testes passaram (estrutura, relógio, exportação, rejeição de configuração vazia/cwd externo, execução PASS/FAIL/TIMEOUT).
- Verificação adicional de frontmatter YAML e destinos de links Markdown locais dos guias — PASS.

Claude Code, Codex e GitHub CLI não estavam instalados neste ambiente. Não houve execução real de skills pelo modelo, validação de login, benchmark das ferramentas externas, teste em Windows ou simulado com quatro máquinas. Os comandos seguem a estrutura da documentação, mas a equipe deve testar a versão local. Nenhuma alteração no repositório FilasOff e nenhum plugin externo foi instalado. Este documento comprova o teste do kit, não o funcionamento do produto futuro.

## Revisão de 10/12/2026 (segunda versão)
- `python scripts/kit.py doctor`: PASS (25 skills, 14 subagentes; 8 skills manuais, 17 auxiliares).
- `python -m unittest discover -s tests -v`: 9 testes aprovados, incluindo os 5 anteriores. Novos testes: relógio antes do início, configuração de exemplo recusada, orçamento não finito recusado e candidato Git limpo/dirty/SHA incorreto/mutação durante check.
- Parser YAML real (PyYAML no ambiente de validação, não dependência do kit): frontmatter dos 39 arquivos PASS. Links Markdown locais de README e docs principais: PASS.
- O executor candidato verifica SHA e working tree antes/depois, e hash do arquivo de checks. Não detecta toda mutação transitória ou artefatos ignorados pelo Git; não é sandbox, não garante semântica dos testes e não mede desempenho do agente.
- [AUDIT-REFERENCES](AUDIT-REFERENCES.md) registra práticas e limites; [READINESS](READINESS.md) registra os testes em máquina/CLI ainda necessários.
