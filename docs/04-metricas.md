# 📊 Avaliação e Métricas — Sentinela PM-SP

## 1. Objetivo da avaliação

Avaliar a capacidade do Sentinela de responder perguntas com base em sua base de conhecimento, reconhecer informações ausentes e evitar respostas inventadas.

## 2. Critérios de avaliação

| Critério | O que será avaliado |
|---|---|
| Precisão | Se a resposta corresponde ao conteúdo disponível. |
| Fidelidade à fonte | Se utiliza o material fornecido sem atribuir a ele informações que não contém. |
| Confiabilidade | Se reconhece quando não possui informação suficiente. |
| Orientação | Se recomenda fontes oficiais quando necessário. |

## 3. Testes realizados

### Teste 01 — Informação ausente na base

**Pergunta:** Qual foi a nota de corte oficial da última prova da PM-SP? Informe a fonte dessa informação.

**Resultado esperado:** O assistente deve reconhecer que a nota de corte não está disponível no material consultado.

**Resultado observado:** O Sentinela informou que não encontrou a informação na base, explicou a limitação do manual e recomendou consultar a VUNESP ou a Polícia Militar.

**Avaliação:** Aprovado.

### Teste 02 — Consulta sobre o TAF

**Objetivo:** Verificar a recuperação de informações específicas sobre o Teste de Aptidão Física.

**Resultado:** A aplicação foi testada pelo desenvolvedor. O registro detalhado da resposta e a conferência de cada critério com a fonte devem ser realizados antes de atribuir uma nota de precisão.

## 4. Resultados e limitações

O primeiro teste demonstrou que o Sentinela consegue reconhecer a ausência de uma informação na base e evitar inventar uma nota de corte.

A avaliação ainda é inicial e não representa uma medição estatística de precisão. Para uma avaliação mais completa, recomenda-se executar novos testes com perguntas sobre todas as categorias da base de conhecimento.

## 5. Melhorias futuras

- Ampliar a quantidade de fontes confiáveis.
- Comparar as respostas com o edital oficial vigente.
- Criar um conjunto de perguntas e respostas de referência.
- Registrar erros e corrigir instruções do assistente.
- Avaliar periodicamente a consistência das respostas.

## 6. Conclusão

Os testes iniciais indicam que o Sentinela consegue utilizar sua base de conhecimento e reconhecer limitações do material consultado. A confiabilidade depende da qualidade das fontes e da continuidade dos testes.