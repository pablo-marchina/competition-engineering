# Gates de tempo e verificação
O relógio e o `verify` são auxiliares locais, não scheduler, sandbox nem avaliador de produto. Use somente se autorizado. Não há comunicação automática entre computadores. Os gates são marcos de tempo (10, 25, 40, 80, 120, 160, 195, 220, 240) descritos em [CARD-240](CARD-240.md).

## Orçamento real de uma rodada
`python scripts/kit.py round --start "2026-12-12T09:00:00-03:00" --requested 25 --minutes 240`
O horário é exemplo; substituir por T0 oficial. Retorna tempo restante, próximo gate, janela efetiva e modo (BUILD, STABILIZE ou DELIVERY). Reserva 3 min para checkpoint antes do próximo gate. Se a janela efetiva for zero, faça handoff/sync. Não cria timer nem encerra a sessão Claude; o humano supervisiona. Após 195 não iniciar opcionais; após 220 foco na entrega. Em treino com duração diferente, os gates são escalados proporcionalmente.

## Verificar a versão final
1. Coloque os comandos reais de teste do produto num `checks.json` (veja `.engineering/checks.example.json`; o exemplo é recusado de propósito). Sem segredos nos argumentos.
2. Num checkout limpo do commit que será entregue: `python scripts/kit.py verify --config CAMINHO/checks.json --task final --budget 120`. Budget em segundos. O relatório local registra SHA e se a árvore estava suja antes e depois.
3. Se o produto está em outro repositório, rode a partir do kit com `--repo /caminho/produto`; os logs ficam no kit, em `.engineering/local/verification/`.
4. PASS de comandos não prova os requisitos. O líder confere a matriz de obrigatórios em RUBRIC.md com outro integrante antes de enviar. Se o commit mudar, rode de novo.
5. Nunca atrasar uma submissão válida por causa de ferramenta interna.
