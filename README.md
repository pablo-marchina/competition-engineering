# Skill set para Claude Code

Repositório de skills e agentes do Claude Code mantido em conjunto, para qualquer tipo de trabalho: produto, código, dados, pesquisa, documentação, case de negócio ou competição. A ideia central é a mesma em todas as skills: entender o pedido antes de construir, provar com evidência real, revisar de forma independente e entregar sem inventar resultado.

Este README é o catálogo oficial e acompanha o repositório: toda skill ou agente adicionado, renomeado ou removido precisa aparecer aqui no mesmo PR. A checagem automática (`scripts/check.py`, rodada no CI) falha se o catálogo e as pastas divergirem.

Nasceu do kit que usamos no Hack Brasil 2026 e foi generalizado; o histórico do kit original continua no Git.

## Instalação

Como plugin do Claude Code (as skills ficam com o prefixo `ce:`, por exemplo `/ce:kickoff`):

```
/plugin marketplace add pablo-marchina/competition-engineering
/plugin install ce@competition-engineering
```

Ou, a partir de um clone, por link simbólico (sem prefixo, e `git pull` atualiza tudo):

```sh
git clone https://github.com/pablo-marchina/competition-engineering.git
cd competition-engineering
scripts/install.sh              # em ~/.claude, vale para todos os projetos
scripts/install.sh ~/meu-projeto  # só em ~/meu-projeto/.claude
```

O instalador nunca sobrescreve uma skill ou agente que já exista com o mesmo nome.

## Como usar

Skills de fluxo são comandos que a pessoa chama (`/kickoff`, `/plan-work`...). As demais o Claude aciona sozinho quando a situação pede, ou você chama pelo nome. Um caminho típico:

```
/kickoff  →  /plan-work  →  /task-cycle T01 (repetir por tarefa)  →  /team-sync  →  /improve  →  /deliver
```

Quando o trabalho precisa guardar estado (requisitos, plano, tarefas, decisões), as skills usam o lugar que o projeto já tem para isso ou, se não houver, a pasta `.engineering/` na raiz do projeto, criando só os arquivos necessários.

## Skills

### Fluxo de trabalho (chamadas manualmente)

| Skill | O que faz | Quando usar |
|---|---|---|
| [kickoff](skills/kickoff/SKILL.md) | Separa requisitos, critérios, restrições e dúvidas do pedido e propõe as frentes | Começo de projeto, case, desafio ou tarefa grande |
| [plan-work](skills/plan-work/SKILL.md) | Decide a abordagem e gera arquitetura, contratos e tarefas com dono e aceite | Depois do kickoff, antes de implementar |
| [task-cycle](skills/task-cycle/SKILL.md) | Contexto, teste, implementação, verificação, revisão e handoff de uma tarefa | Cada tarefa de implementação |
| [team-sync](skills/team-sync/SKILL.md) | Junta o estado das pessoas, integra PRs revisados e reprioriza | Pontos de controle em equipe |
| [improve](skills/improve/SKILL.md) | Escolhe a melhoria de maior ganho e mede antes e depois | Base verde e tempo sobrando |
| [deliver](skills/deliver/SKILL.md) | Fixa a versão candidata, verifica em ambiente limpo e prepara a entrega | Antes de entregar, publicar ou submeter |

### Entender e decidir

| Skill | O que faz | Quando usar |
|---|---|---|
| [problem-frame](skills/problem-frame/SKILL.md) | Dor, afetados, dados, soluções candidatas, métrica de impacto e escolha | Pedido aberto de negócio, produto ou impacto |
| [research](skills/research/SKILL.md) | Pesquisa de domínio, referências, métodos ou avaliação com fontes | Decisão que depende de informação nova |
| [spike](skills/spike/SKILL.md) | Experimento pequeno e descartável para testar uma hipótese arriscada | API, biblioteca, dado ou método que pode derrubar o plano |
| [strategy](skills/strategy/SKILL.md) | Compara alternativas e recomenda uma com fallback | Escolher abordagem |
| [architecture](skills/architecture/SKILL.md) | Especificação, componentes, contratos e decisões justificadas | Solução que precisa de estrutura ou divisão entre pessoas |

### Construir

| Skill | O que faz | Quando usar |
|---|---|---|
| [context-pack](skills/context-pack/SKILL.md) | Pacote de contexto da tarefa sem carregar o repositório inteiro | Antes de mexer em código que você não domina |
| [test-plan](skills/test-plan/SKILL.md) | Métricas, oráculo, casos e primeiro teste que falha | Antes de implementar ou otimizar |
| [tdd-slice](skills/tdd-slice/SKILL.md) | Menor fatia com teste primeiro, respeitando contratos | Escrever o código de uma tarefa |
| [root-cause](skills/root-cause/SKILL.md) | Causa raiz, correção mínima e regressões, com limite de tentativas | Teste, build ou comportamento falhando |
| [algorithm](skills/algorithm/SKILL.md) | Especificação formal, oráculo, propriedades e limites | Problema fechado ou desempenho crítico |
| [data-ai](skills/data-ai/SKILL.md) | Dados, ML, RAG ou LLM com linha de base e avaliação honesta | Tarefa com dataset, modelo ou agente |
| [ui-design](skills/ui-design/SKILL.md) | Direção visual, tokens, componentes e jornada validada no navegador | Interface que importa para o resultado |
| [synthetic-data](skills/synthetic-data/SKILL.md) | Dados fictícios reproduzíveis e rotulados | Faltam dados permitidos para testar ou demonstrar |

### Verificar

| Skill | O que faz | Quando usar |
|---|---|---|
| [verify-evidence](skills/verify-evidence/SKILL.md) | Roda verificações reais e registra SHA, comando e resultado | Antes de dizer que funciona, revisar ou integrar |
| [independent-review](skills/independent-review/SKILL.md) | Revisão em contexto novo: conformidade e depois qualidade, ou crítica de plano | Antes de integrar PR ou aprovar plano |
| [acceptance-check](skills/acceptance-check/SKILL.md) | Avaliador cético com matriz requisito a requisito | Antes de entregar |
| [security-check](skills/security-check/SKILL.md) | Segredos, dados pessoais, autorização, injeção, dependências e ferramentas de IA | Dados, APIs, auth, plugins ou antes de publicar |
| [resilience](skills/resilience/SKILL.md) | Timeouts, retries seguros, idempotência, logs e fallback | Dependência de API, banco ou infraestrutura |
| [ux-eval](skills/ux-eval/SKILL.md) | Fluxo, acessibilidade, estados e responsividade no navegador real | Depois de implementar ou mudar uma tela |

### Comunicar e continuar

| Skill | O que faz | Quando usar |
|---|---|---|
| [readme](skills/readme/SKILL.md) | README de produto conferido no código: problema, solução, impacto, como rodar | Documentar um projeto para outras pessoas |
| [demo](skills/demo/SKILL.md) | Roteiro e produção de demo ligada a evidências reais | Apresentar o trabalho |
| [handoff](skills/handoff/SKILL.md) | Checkpoint reproduzível com SHA, resultados e próximo passo | Antes de compactar, trocar de tarefa ou passar adiante |
| [resume-work](skills/resume-work/SKILL.md) | Reconstrói o estado real e retoma sem refazer | Voltar a um trabalho interrompido |

### Manter o skill set

| Skill | O que faz | Quando usar |
|---|---|---|
| [capability-scout](skills/capability-scout/SKILL.md) | Encontra, audita e testa skills, MCPs e ferramentas externas | Falta uma capacidade ou alguém sugere instalar algo |
| [new-skill](skills/new-skill/SKILL.md) | Cria ou altera skill ou agente seguindo as convenções e atualiza este catálogo | Adicionar ou mudar algo neste repositório |

## Agentes

Subagentes somente leitura, chamados pelas skills ou diretamente, cada um com modelo e esforço próprios.

| Agente | Papel | Modelo |
|---|---|---|
| [explorer](agents/explorer.md) | Mapeia arquivos, símbolos, testes e comandos de um repositório | haiku |
| [requirements-analyst](agents/requirements-analyst.md) | Extrai requisitos, critérios e riscos de um pedido | sonnet |
| [strategist](agents/strategist.md) | Critica alternativas e recomenda decisão com fallback | opus |
| [architect](agents/architect.md) | Revisa especificação, arquitetura, contratos e plano | opus |
| [domain-researcher](agents/domain-researcher.md) | Pesquisa o domínio do problema com fontes | sonnet |
| [benchmark-researcher](agents/benchmark-researcher.md) | Compara produtos e projetos parecidos | sonnet |
| [method-researcher](agents/method-researcher.md) | Avalia métodos, algoritmos e bibliotecas | sonnet |
| [test-designer](agents/test-designer.md) | Desenha casos de teste independentes | sonnet |
| [spec-reviewer](agents/spec-reviewer.md) | Confere o diff contra cada requisito | sonnet |
| [code-reviewer](agents/code-reviewer.md) | Revisa lógica, segurança, regressões e manutenção | sonnet |
| [data-reviewer](agents/data-reviewer.md) | Revisa método, dados e métricas | sonnet |
| [security-reviewer](agents/security-reviewer.md) | Analisa riscos de segurança, privacidade e licenças | opus |
| [release-reviewer](agents/release-reviewer.md) | Revisa evidências de entrega ou release | sonnet |
| [visual-reviewer](agents/visual-reviewer.md) | Critica screenshots e experiência de interface | sonnet |
| [demo-planner](agents/demo-planner.md) | Planeja demo e roteiro | sonnet |
| [optimizer](agents/optimizer.md) | Prioriza melhorias por ganho e esforço | sonnet |
| [acceptance-judge](agents/acceptance-judge.md) | Avaliador cético e independente | opus |

## Ferramentas externas

O [catálogo de ferramentas](docs/TOOLS.md) lista skills, plugins e MCPs de terceiros que complementam este repositório. Nada é instalado automaticamente; avalie com a skill capability-scout antes de adotar.

## Como contribuir

1. Crie uma branch a partir da `main` atualizada.
2. Para criar ou mudar uma skill ou agente, siga a skill [new-skill](skills/new-skill/SKILL.md): pasta `skills/<nome>/SKILL.md` com `name` igual ao nome da pasta e `description` dizendo o que faz e quando usar; agentes em `agents/<nome>.md`, somente leitura.
3. Atualize as tabelas deste README no mesmo PR.
4. Rode a checagem e os testes:

```sh
python3 scripts/check.py
python3 -m unittest discover -s tests -v
```

5. Abra o PR para a `main` descrevendo o que mudou e o resultado dos testes.

## Estrutura

```
.claude-plugin/   manifesto do plugin e do marketplace
skills/           uma pasta por skill (SKILL.md e arquivos de apoio)
agents/           um arquivo por subagente
docs/TOOLS.md     catálogo de ferramentas externas
scripts/          check.py (catálogo e formato) e install.sh (links simbólicos)
tests/            testes da checagem
```
