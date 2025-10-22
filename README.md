# Chatbot Fanalca

**Asistente virtual corporativo basado en información oficial de Fanalca S.A.**  
Desarrollado con **Streamlit**, **Ollama** y un motor de recuperación semántica basado en **TF-IDF**.  
El objetivo de este proyecto es ofrecer respuestas precisas, confiables y con un tono institucional, utilizando únicamente la información recopilada desde fuentes oficiales de Fanalca.

---

## 🧭 Descripción general

El **Chatbot Fanalca** es un asistente virtual de tipo ChatGPT, entrenado sobre una base de conocimiento local que contiene información pública y verificada de la empresa Fanalca S.A.  
Permite a los usuarios realizar consultas relacionadas con la historia, misión, visión, unidades de negocio, sostenibilidad y otras áreas corporativas de la compañía.

El chatbot utiliza un modelo de lenguaje **open-source** (ej. `deepseek-r1:8b`) ejecutado localmente mediante **Ollama**, lo que garantiza independencia de servicios externos, privacidad de los datos y tiempos de respuesta eficientes.

---

## 🚀 Objetivos del proyecto

- Facilitar el acceso a información institucional de Fanalca S.A.
- Proporcionar una experiencia de conversación fluida y profesional.
- Evitar respuestas inventadas (alucinaciones) limitando el modelo al contexto real.
- Integrar un flujo de recuperación de contexto (RAG) adaptable a futuras versiones con LangChain.

---

## ⚙️ Tecnologías utilizadas

| Tecnología | Propósito |
|-------------|-----------|
| **Python** | Lenguaje principal del proyecto |
| **Streamlit** | Interfaz web interactiva |
| **Ollama** | Ejecución local del modelo LLM |
| **scikit-learn (TF-IDF)** | Recuperación de contexto textual |
| **NumPy** | Manipulación de vectores y cálculos |
| **LangChain (opcional)** | Orquestación de modelos y pipelines de IA |

---

## 🧩 Características principales

- Interfaz moderna con **estilo ChatGPT** (fondo oscuro, mensajes alternados).
- Recuperación de contexto mediante **TF-IDF y similitud coseno**.
- **Modelo local** ejecutado con Ollama (sin conexión a internet requerida).
- **Prompt corporativo optimizado** para lenguaje formal.
- **Historial de conversación persistente** por sesión de usuario.
- Código modular y fácilmente extensible a RAG completo con LangChain.

---

## 🧠 Arquitectura general

```mermaid
flowchart TD
    A[Usuario] -->|Consulta| B[Interfaz Streamlit]
    B --> C[Motor de Recuperación TF-IDF]
    C --> D[Contexto relevante]
    D --> E[Prompt del Sistema]
    E --> F[Modelo LLM vía Ollama]
    F -->|Respuesta| B
    subgraph Datos
    G[fanalca_knowledge_base.json]
    end
    C <---> G
