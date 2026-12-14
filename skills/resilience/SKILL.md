---
name: resilience
description: Valida comportamento sob falha de serviços externos, deploy, persistência e latência: timeouts, retries seguros, idempotência, logs e fallback. Use quando o trabalho depende de API, banco, fila ou infraestrutura.
---

# resilience

Argumentos: $ARGUMENTS (dependência ou fluxo).

1. Faça um teste real de acesso: autenticação, schema, limites e erros.
2. Defina timeout, retries limitados só para falhas transitórias e operações seguras, backoff com jitter, idempotência para operações com efeito e fallback identificado.
3. Teste timeout, 429, 5xx, dados malformados e duplicidade. Erro deve ficar visível, não engolido.
4. Logs úteis e sanitizados: id da requisição, etapa, duração, status e erro, sem dados pessoais.
5. Para desempenho, compare o mesmo cenário, máquina e amostra; não generalize amostra pequena.

Configuração fora do código, dependências fixadas e seed determinística. Não afirme integração real quando ela é simulada.
