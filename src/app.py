
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Carrega as configurações
load_dotenv()

# Localiza a base de conhecimento
BASE_PATH = Path(__file__).resolve().parent.parent / "data" / "base_conhecimento.md"

st.set_page_config(
    page_title="Sentinela PM-SP",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Sentinela — Assistente PM-SP")
st.write("Seu assistente virtual de estudos para o concurso de Soldado PM-SP.")

# Verifica se a base existe
if not BASE_PATH.exists():
    st.error("Arquivo base_conhecimento.md não encontrado na pasta data.")
    st.stop()

# Lê a base de conhecimento
base_conhecimento = BASE_PATH.read_text(encoding="utf-8")

# Verifica a chave da API
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.warning("Configure sua chave GEMINI_API_KEY para iniciar o assistente.")
    st.stop()

# Inicializa o Gemini
client = genai.Client(api_key=api_key)

# Instruções do assistente
instrucoes = f"""
Você é o Sentinela, um assistente virtual para candidatos ao concurso
de Soldado da Polícia Militar do Estado de São Paulo.

REGRAS:
- Responda sempre em português brasileiro.
- Utilize a base de conhecimento fornecida.
- Não invente datas, requisitos, notas ou informações.
- Se não encontrar a resposta na base, diga:
  "Não encontrei essa informação no material disponível."
- Diferencie informações do manual de informações confirmadas
  no edital oficial.
- Não apresente questões autorais como questões oficiais da VUNESP.

BASE DE CONHECIMENTO:
{base_conhecimento}
"""

# Histórico da conversa
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Exibe mensagens anteriores
for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])

# Campo para enviar perguntas
pergunta = st.chat_input("Digite sua dúvida sobre o concurso...")

if pergunta:
    st.session_state.mensagens.append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    # Prepara o histórico para a IA
    historico = "\n".join(
        f'{m["role"]}: {m["content"]}'
        for m in st.session_state.mensagens[-8:]
    )

    with st.chat_message("assistant"):
        with st.spinner("Sentinela está analisando sua pergunta..."):
            try:
                resposta = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=historico,
                    config=types.GenerateContentConfig(
                        system_instruction=instrucoes,
                        temperature=0.2
                    )
                )

                texto_resposta = resposta.text or (
                    "Não foi possível gerar uma resposta."
                )

            except Exception as erro:
                texto_resposta = (
                    f"Não foi possível consultar a inteligência artificial: {erro}"
                )

            st.markdown(texto_resposta)

    st.session_state.mensagens.append({
        "role": "assistant",
        "content": texto_resposta
    })
