import streamlit as st
from ollama import chat
import json
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ----------------------------
# Cargar base de conocimiento
# ----------------------------
@st.cache_resource
def load_knowledge_base():
    with open("fanalca_knowledge_base.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    docs = []
    for d in data:
        # extrae cada fragmento de texto
        text = re.sub(r'\s+', ' ', d["texto"]).strip()
        docs.append(text)
    return docs

knowledge_base = load_knowledge_base()

# ----------------------------
# Crear matriz TF-IDF
# ----------------------------
vectorizer = TfidfVectorizer(stop_words=None)
tfidf_matrix = vectorizer.fit_transform(knowledge_base)

# ----------------------------
# Función para buscar contexto relevante
# ----------------------------
def get_context(query, top_n=3):
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, tfidf_matrix).flatten()
    idxs = similarities.argsort()[-top_n:][::-1]
    return [knowledge_base[i] for i in idxs]

# ----------------------------
# Interfaz Streamlit
# ----------------------------
st.title("Chatbot Fanalca 🤖")
st.write("Asistente virtual basado en el conocimiento público de Fanalca S.A.")

user_input = st.text_input("Haz tu pregunta:", "¿Qué negocios tiene Fanalca?")

if user_input:
    context = get_context(user_input)
    context_text = "\n\n".join(context)

    system_prompt = f"""
    Eres un asistente virtual experto en la empresa Fanalca S.A.
    Responde siempre basándote exclusivamente en el siguiente contexto:
    {context_text}

    Si no encuentras la información en el contexto, responde con:
    "Lo siento, no tengo esa información disponible en este momento."
    """

    response = chat(model="deepseek-r1:8b", messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ])

    st.subheader("Respuesta:")
    st.write(response["message"]["content"])