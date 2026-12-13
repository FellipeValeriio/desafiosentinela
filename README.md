# 🛡️ Sentinela — Assistente Virtual de Estudos PM-SP

## Sobre o projeto

O Sentinela é um assistente virtual desenvolvido em Python para apoiar candidatos que estão se preparando para o concurso de Soldado da Polícia Militar do Estado de São Paulo (PM-SP).

O projeto utiliza inteligência artificial generativa para responder dúvidas com base em uma base de conhecimento preparada a partir de um material de estudo sobre o concurso.

## Objetivos

- Facilitar o acesso a informações sobre o concurso.
- Apoiar a preparação dos candidatos.
- Responder dúvidas sobre as etapas do processo seletivo.
- Reduzir respostas inventadas por meio de instruções de confiabilidade.
- Orientar o candidato a consultar fontes oficiais quando necessário.

## Tecnologias utilizadas

- Python
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## Estrutura do projeto

```text
desafiosentinela/
├── data/
│   ├── base_conhecimento.md
│   └── fontes_estudo/
│       └── Manual_Concurso_PM_SP_2026.pdf
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   └── 03-prompts.md
├── src/
│   └── app.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar

1. Instale o Python.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_aqui
```

4. Execute a aplicação:

```bash
streamlit run src/app.py
```

5. Acesse o endereço local exibido pelo Streamlit.

## Confiabilidade e limitações

O Sentinela utiliza uma base de conhecimento específica e possui instruções para não inventar informações.

Quando não encontra uma resposta no material disponível, deve informar essa limitação e orientar o usuário a consultar fontes oficiais, como a Fundação VUNESP e a Polícia Militar do Estado de São Paulo.

O material utilizado é uma fonte de preparação, não substituindo o edital oficial.

## Avaliação

Os testes do projeto verificam a capacidade de:

- Recuperar informações disponíveis na base.
- Reconhecer informações ausentes.
- Evitar inventar dados.
- Diferenciar o material de estudo das informações oficiais.

## Autor

Projeto desenvolvido como desafio prático de estudo em Inteligência Artificial e desenvolvimento Python.

**Sentinela — Informação, preparação e confiabilidade.**