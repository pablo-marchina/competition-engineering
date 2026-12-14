---
name: synthetic-data
description: Gera dados fictícios realistas e reproduzíveis (semente fixa) para demo e testes, sem dados pessoais reais e rotulados como sintéticos. Use quando faltam dados permitidos para testar ou demonstrar.
---

# synthetic-data

Argumentos: $ARGUMENTS (entidade e volume opcional).

1. Leia o schema real ou o contrato e os exemplos disponíveis.
2. Defina entidades, campos com tipo e unidade, volume pequeno (dezenas a centenas de linhas costumam bastar), distribuições plausíveis com fonte e casos de borda (vazio, limite, inválido, empate).
3. Gere com script determinístico versionado (por exemplo `scripts/seed.py` ou `scripts/seed.ts`) com semente fixa, de preferência para arquivo JSON, CSV ou SQL.
4. Nomes, e-mails, documentos e endereços claramente fictícios (domínio `example.com`, identificadores de teste).
5. Marque os dados como sintéticos no arquivo, na interface e no README.

Verifique que o script reproduz o mesmo resultado, respeita o schema e que nenhum valor veio de pessoa real. Separe fixtures válidas de casos negativos. Métrica calculada sobre dado sintético deve dizer isso onde for citada.
