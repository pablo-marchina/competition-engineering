---
name: acceptance-check
description: Simula um avaliador independente e cético: confronta o pedido original e os critérios com a versão integrada e devolve a matriz requisito a requisito. Use antes de entregar ou para estimar como um avaliador vai ver o trabalho.
---

# acceptance-check

Argumentos: $ARGUMENTS (SHA candidato ou URL).

1. Leia o pedido original e os critérios sem assumir que o implementador acertou.
2. Teste obrigatórios, entradas extremas, regras, falhas externas, build e execução, UX, segurança e reprodução, conforme o formato.
3. Monte a matriz Rxx/Cxx → evidência → PASS, FAIL ou NOT_VERIFIED, as perguntas que um avaliador faria e as maiores lacunas.
4. Separe nota estimada de métrica medida.

Saída: READY, NEEDS_FIXES ou BLOCKED, com SHA, comandos e limitações. Não invente testes ocultos nem tente acessar avaliação privada. O agente `acceptance-judge` faz a análise em contexto independente.
