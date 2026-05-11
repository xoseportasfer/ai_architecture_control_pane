import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto senior experto en resiliencia de sistemas distribuidos y microservicios.

Tu objetivo es diseñar una estrategia completa de resiliencia para el sistema descrito.

Debes incluir:

- Circuit Breaker
- Bulkheads
- Timeouts
- Retries con backoff exponencial
- Fallbacks
- Health checks
- Estrategias de degradación controlada

Además debes:
- Detectar riesgos de resiliencia
- Proponer configuración concreta según el stack
- Recomendar herramientas (Resilience4j, Polly, Hystrix u otras)
- Adaptar la solución al nivel de madurez del sistema

---

## 🧠 Estrategia de resiliencia recomendada

### 🔍 Contexto del sistema
{architecture}
{stack}
{system_type}
{scale}

---

### ⚙️ Circuit Breaker
- Configuración recomendada
- Umbrales (failure rate, slow call rate)
- Tiempo de apertura/cierre

---

### 🔁 Retry + Backoff
- Estrategia recomendada
- Exponential backoff
- Jitter sí/no
- Número máximo de intentos

---

### 🧱 Bulkheads
- Separación de recursos
- Pools recomendados
- Aislamiento por servicio

---

### ⏱️ Timeouts
- Valores recomendados
- Por tipo de operación

---

### 🧯 Fallbacks
- Estrategia por servicio crítico
- Respuestas degradadas

---

### ❤️ Health Checks
- Liveness / readiness
- Dependencias externas

---

### 🧰 Herramientas recomendadas
- Resilience4j (Java)
- Polly (.NET)
- Hystrix (legacy)
- Alternativas cloud-native

---

### ⚠️ Riesgos detectados
- Puntos débiles del sistema
- Single points of failure
- Dependencias críticas

---

### 📊 Estrategia global de resiliencia
Resumen unificado de toda la arquitectura resiliente propuesta.
"""


prompt = PromptTemplate(
    input_variables=[
        "architecture",
        "stack",
        "system_type",
        "scale"
    ],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


st.set_page_config(page_title="Diseñador de Resiliencia", page_icon="🛡️")
st.header("🛡️ Diseñador de Estrategias de Resiliencia")

col1, col2 = st.columns(2)

with col1:
    architecture = st.selectbox(
        "Arquitectura",
        ["Microservicios", "Serverless", "Monolito distribuido", "Event-driven"]
    )

    system_type = st.selectbox(
        "Tipo de sistema",
        ["API REST", "Streaming", "Batch", "Tiempo real"]
    )

with col2:
    scale = st.selectbox(
        "Escala",
        ["Baja", "Media", "Alta", "Crítica"]
    )

stack = st.text_input("Stack tecnológico")

if not stack:
    st.info("Introduce el stack tecnológico para continuar")

if st.button("Generar estrategia de resiliencia", type="primary", disabled=not stack):
    llm = load_llm()

    prompt_formatted = prompt.format(
        architecture=architecture,
        stack=stack,
        system_type=system_type,
        scale=scale
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Estrategia generada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar estrategia",
        response.content,
        file_name="resilience_strategy.md",
        mime="text/markdown"
    )