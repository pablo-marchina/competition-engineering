---
name: deliver
description: Prepara a entrega final: versão candidata fixa, execução limpa, matriz de requisitos, revisão adversarial, README, demo, segurança e plano de contingência. Use antes de entregar, publicar ou submeter.
disable-model-invocation: true
model: sonnet
effort: high
---

# deliver

Argumentos: $ARGUMENTS (opcional: SHA candidato ou prazo).

1. Congele extras. Identifique o SHA candidato, ambiente, comandos de instalação, execução e teste, e o formato exigido da entrega.
2. Finalize `readme` antes de fixar o SHA; depois disso só revisão sem edição.
3. Em clone ou worktree limpo do SHA: instalar, buildar, testar, smoke e fluxo principal. Abra links e URL publicada.
4. Rode `acceptance-check` para a matriz Rxx/Cxx → PASS, FAIL ou NOT_VERIFIED, e `security-check` para segredos, licenças e dados pessoais.
5. Prepare `demo` se fizer parte da entrega, sempre com dados reais ou simulação rotulada, e um fallback (gravação ou execução local).
6. Correção crítica muda o SHA: repita as verificações afetadas.
7. Retorne READY ou BLOCKED com a lista de pendências. A entrega, o envio e a confirmação de recebimento são humanos.

Entregue cedo e confirme o recebimento; não perca o prazo por causa de um ajuste interno.
