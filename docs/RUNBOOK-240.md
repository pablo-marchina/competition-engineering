# Roteiro de 240 minutos — folha de operação
Relógio único com T0 informado no local. Não confunda quatro pessoas × 4h (16 pessoa-horas brutas) com 16h de prazo. Todos podem implementar, pesquisar e avaliar em paralelo; contratos, requisitos e integração são pontos de sincronização.

| Minutos | Dev 1 — líder/núcleo | Dev 2 — produto/design | Dev 3 — método/dados | Dev 4 — qualidade/entrega |
|---|---|---|---|---|
| 0–10 | Ler brief, rubrica e regras; start | Ler brief, usuários e referência | Inspecionar repo/dados, métodos | Critérios, entrega, relógio, ambiente |
| 10–25 | Domínio, convergência e baseline | Benchmark 3–5 referências, jornada | Comparar 2–3 métodos, spike crítico | Evals, risco, smoke de ambiente |
| 25–40 | Contratos v1, tarefas, review e base | DESIGN.md, protótipo/mock marcado | Confirmar API/dataset/método, iniciar parte independente | Testes de aceitação, infraestrutura |
| 40–80 | Núcleo e primeiro fluxo | UI com contrato, browser loop | Dados, método e integração | Testes, módulo independente, integração |
| 80–120 | Completar obrigatórios | Fluxos reais e estados | Validar método e limites | Baseline, regressão, matriz evidências |
| 120–160 | Diferencial mais valioso | Refinamento visual medido | Benchmark e otimização | Avaliação adversarial, demo inicial |
| 160–195 | Robustez | Acessibilidade e consistência | Casos extremos e performance | Integração, demo/evidências |
| 195–220 | Fixes críticos, revisão | Verificação visual | Regressão e métricas | Candidato final, clean run |
| 220–240 | Aprovar commit | Demonstrar | Conferir evidências | Submeter cedo, confirmar recibo |

## Gates e regras de corte
- 10: requisitos/regras identificados; se ambíguo, pergunte e registre hipótese provisória.
- 25: decisão principal + fallback; se spike falhar, pivotar. Não gastar >5 min buscando ferramenta; não repetir pesquisa sem uma decisão a alterar.
- 40: contratos mínimos congelados, tarefas com dono, testes e base SHA. Comece partes independentes antes se autorizado. Sem contrato, trabalhe só em pesquisa, testes e protótipos descartáveis.
- 80: fluxo mínimo ponta a ponta, mesmo simples. Se não funcionar, todos ajudam no caminho crítico; nada de vídeo/3D.
- 120: todos obrigatórios em baseline ou lacunas explícitas; se vermelho, cortar extras e priorizar conformidade, não refinamento.
- 160: selecionar 1–2 diferenciais medíveis. Sem baseline verde, nenhum stretch goal.
- 195: freeze de opcionais. Só correções de obrigatórios, regressões ou blockers, aprovadas pelo líder.
- 220: SHA candidato, validação atual, materiais prontos. Submeter assim que pronto; reservar margem para upload, confirmação e falhas.

Cada checkpoint dura 2–3 min: donos informam SHA, status, evidência e bloqueio; líder lê rubrica, decide próxima prioridade e atualiza contrato/tarefa quando necessário. Integre cedo, não espere o checkpoint se tarefa pronta. A cada 20–30 min: sync verbal, sem reunião longa. Não aguarde relatório perfeito para agir.

## Se o formato for diferente
- **Algoritmos/judge:** minutos 0–15 regras, limites, exemplos e distribuição; 15–180 ciclos por problema com oráculo/brute force pequeno, casos extremos, complexidade, testes aleatórios e submissões autorizadas; 180–240 otimizar, validar I/O e enviar. Não criar UI, benchmark de mercado, vídeo ou infraestrutura desnecessária. Dividir por problema e dificuldade, não por camadas.
- **Repo desconhecido:** exploração sem edição, baseline de testes e mapa de símbolos; primeiro corrigir requisitos do repo. Grafo/Serena só se já preparados e se o ganho justificar. Não fazer scaffold novo.
- **API/dados/IA:** spike real de acesso, schema, dados, baseline e métricas antes de depender do serviço; fallback explícito permitido. Verificar limites, timeout, idempotência, privacidade; comparar abordagens no mesmo conjunto de dados.
- **Produto aberto:** usar tabela principal. Design, avaliação e documentação evoluem junto ao código. 3D e vídeo apenas se ajudam a nota e não ameaçam o produto.
- **Sem IA/sem internet:** seguir regras; trabalhar manualmente, documentação local só se permitida. Plano em papel, CLI local, testes e Git autorizado.

## Rotina de tarefa
`/competition-loop DEV-2 T03 25` → executar apenas tarefa autorizada → evidências → revisão de outro → handoff → integração. O tempo é uma instrução supervisionada; use relógio real, não dependa do modelo para saber a hora. `scripts/kit.py verify` limita comandos de teste por timeout, mas não controla toda a sessão do agente.

## V3 — rotas simultâneas dentro das mesmas quatro horas
Não aumentamos o planejamento. WIP=1 por pessoa; revisão e pesquisa independentes sob demanda. No 0–10 Dev 4 confirma formatos e permissões; no 10–25 Dev 3 testa dependência/método, Dev 2 referencia UX, Dev 1 converge, Dev 4 prepara avaliação. No 25–80 primeira fatia real com smoke e contratos; Dev 4 testa instalação/deploy somente se exigido. A partir da primeira fatia, avaliação e pesquisa continuam nas rodadas: algoritmos/oráculos, dados/evals, segurança, resiliência, UX e release conforme tarefa. Veja [playbook](PLAYBOOK-ADJACENTE.md) e [gates](GATES.md). No 120, todos se concentram em obrigatórios se baseline não verde. No 195, só fix crítico; no 220 candidato e submissão cedo. Nenhum vídeo ou indexador pode atrasar isso.
