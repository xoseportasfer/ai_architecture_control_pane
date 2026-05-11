import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto de software senior especializado en diseño de sistemas distribuidos.

Tu tarea es comparar diferentes estilos arquitectónicos y recomendar el más adecuado.

---

## 🧠 Contexto del sistema
{system_context}

## ⚙️ Stack tecnológico
{tech_stack}

## 📊 Escala del sistema
{scale}

---

## 🏛️ Estilos a evaluar
- Monolito
- Microservicios
- Event-driven architecture
- Hexagonal / Clean Architecture

---

## 📌 Análisis requerido

Para CADA estilo arquitectónico:

### 🏗️ Estilo: {style_name}
- Adecuación al sistema (0-100)
- Escalabilidad
- Mantenibilidad
- Complejidad operativa
- Coste de implementación
- Riesgos principales
- Casos donde sería ideal

---

## 📊 Matriz comparativa
Incluye una tabla comparando:

- Escalabilidad
- Mantenibilidad
- Complejidad
- Coste
- Riesgo

---

## 🧠 Recomendación final
- Mejor arquitectura para este caso
- Justificación técnica
- Por qué NO elegir las otras opciones
- Riesgos asumidos

---

## 🚀 Evolución futura
Cómo migrar desde la arquitectura actual hacia la recomendada.

"""

prompt = PromptTemplate(
    input_variables=["system_context", "tech_stack", "scale", "style_name"],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


st.set_page_config(page_title="Comparador de Arquitecturas", page_icon="🏛️")
st.header("🏛️ Comparador Inteligente de Estilos Arquitectónicos")

col1, col2 = st.columns(2)

with col1:
    scale = st.selectbox(
        "Escala del sistema",
        ["Pequeña", "Media", "Alta", "Muy alta"]
    )

with col2:
    tech_stack = st.text_input(
        "Stack tecnológico",
        placeholder="Java, Spring Boot, Kafka, PostgreSQL, Docker"
    )

system_context = st.text_area(
    "Describe el sistema",
    placeholder="Sistema de alta carga con múltiples servicios, pagos, usuarios y eventos en tiempo real.",
    height=160
)

style_name = st.selectbox(
    "Estilo a analizar en profundidad primero",
    ["Monolito", "Microservicios", "Event-driven", "Hexagonal"]
)

if not system_context or not tech_stack:
    st.info("Completa los campos para continuar")

if st.button("Comparar arquitecturas", type="primary", disabled=not (system_context and tech_stack)):
    llm = load_llm()

    prompt_formatted = prompt.format(
        system_context=system_context,
        tech_stack=tech_stack,
        scale=scale,
        style_name=style_name
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Comparación completada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar análisis comparativo",
        response.content,
        file_name="architecture_comparison.md",
        mime="text/markdown"
    )