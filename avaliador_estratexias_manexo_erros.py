import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto senior experto en resiliencia de sistemas, manejo de errores y sistemas distribuidos.

Analiza el sistema y su estrategia actual de manejo de errores.

Detecta antipatrones como:
- Swallowing exceptions
- Errores genéricos sin contexto
- Falta de logging estructurado
- Ausencia de retries
- Ausencia de circuit breakers
- Falta de fallback

Propón una estrategia unificada de manejo de errores.

Incluye ejemplos en el lenguaje: {language}

---

STACK:
{stack}

ARQUITECTURA:
{architecture}

MADUREZ:
{maturity}

TIPO DE SISTEMA:
{system_type}

EJEMPLOS ACTUALES DE ERRORES:
{error_examples}

---

RESPUESTA:

1. Diagnóstico
2. Antipatrones detectados
3. Evaluación de robustez
4. Estrategia recomendada
5. Ejemplo de código
6. Patrones recomendados
7. Observabilidad
"""


prompt = PromptTemplate(
    input_variables=[
        "stack",
        "architecture",
        "maturity",
        "language",
        "system_type",
        "error_examples"
    ],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


st.set_page_config(page_title="Evaluador de Manejo de Errores", page_icon="🧯")
st.header("🧯 Evaluador de Manejo de Errores")

col1, col2 = st.columns(2)

with col1:
    architecture = st.selectbox(
        "Arquitectura",
        ["Monolito", "Microservicios", "Serverless", "Híbrida"]
    )

    system_type = st.selectbox(
        "Tipo de sistema",
        ["API REST", "Event-driven", "Batch", "Tiempo real"]
    )

with col2:
    language = st.selectbox(
        "Lenguaje",
        ["Java", "Python", "JavaScript", "C#", "Go"]
    )

    maturity = st.selectbox(
        "Madurez",
        ["Baja", "Media", "Alta"]
    )

stack = st.text_input("Stack tecnológico")

error_examples = st.text_area("Ejemplos de manejo de errores")

missing = []
if not stack:
    missing.append("stack")
if not error_examples:
    missing.append("errores")

if missing:
    st.info(f"Completa: {', '.join(missing)}")

if st.button("Evaluar", type="primary", disabled=bool(missing)):
    llm = load_llm()

    prompt_formatted = prompt.format(
        stack=stack,
        architecture=architecture,
        maturity=maturity,
        language=language,
        system_type=system_type,
        error_examples=error_examples
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Evaluación completada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar informe",
        response.content,
        file_name="error_handling_evaluation.md",
        mime="text/markdown"
    )