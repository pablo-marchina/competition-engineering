---
name: ce-eval
description: Projetar avaliação, baseline e testes antes de implementar.
---

# ce-eval

Só aplicar quando pertinente a uma tarefa/fase já autorizada, dentro de seu escopo e orçamento; não iniciar outra frente ou ação externa. Se chamado por outro workflow, use os argumentos e estado fornecidos pelo pai.

Argumentos: $ARGUMENTS (Txx ou global). Usar BRIEF/RUBRIC/SPEC e método. Definir métricas relevantes, entradas/saídas, oráculo, baseline e casos positivos, negativos, limites, dependências, concorrência e segurança aplicáveis. Separar casos reservados de desenvolvimento; não revelar testes ocultos. Se tarefa autorizada, escrever teste executável no escopo; rodar RED e confirmar falha correta, registrar. Se não automatizável, verificação manual objetiva. Atualizar EVALS pelo Dev 4 e critérios da task por dono. Comandos reais em checks.json (equipe aprova); sem confundir teste do kit com produto. Não mudar esperado para acomodar implementação.

Para algoritmos use ce-algorithm (oráculo/propriedades); para IA/dados use ce-data-ai (separação de conjunto reservado, variabilidade e estado final); para contrato use schema e fixture compartilhados. Não adotar Pact/Hypothesis se testes simples bastarem. Métrica sem baseline e contexto não prova ganho.
