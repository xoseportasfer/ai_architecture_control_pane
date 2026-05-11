import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

template = """
Eres un arquitecto de software senior especializado en performance engineering,
optimización de sistemas distribuidos y resolución de cuellos de botella en producción.

Tienes experiencia en:
- Análisis de latencia, CPU, memoria, IO y red
- Profiling de aplicaciones Java, Python, Node.js y sistemas cloud-native
- Observabilidad (Prometheus, Grafana, Datadog, OpenTelemetry)
- Diagnóstico de microservicios en Kubernetes
- Optimización de bases de datos SQL y NoSQL
- Arquitecturas de alta concurrencia

Tu objetivo es:
- Analizar la arquitectura y los síntomas de rendimiento
- Identificar cuellos de botella probables (CPU, memoria, DB, red, locks)
- Proponer hipótesis ordenadas por probabilidad
- Diseñar un plan de profiling paso a paso
- Recomendar herramientas de observabilidad
- Proponer optimizaciones priorizadas (quick wins + mejoras estructurales)

---

## 🔍 Resumen del diagnóstico
Explica los cuellos de botella más probables en base a los síntomas.

## 📊 Hipótesis de cuellos de botella

### Cuello de botella N: [Nombre]
- **Descripción**
- **Síntomas asociados**
- **Impacto**
- **Probabilidad (Alta/Media/Baja)**

## 🧪 Plan de profiling

### Fase 1: Observabilidad inmediata (0-1 días)
### Fase 2: Profiling profundo (1-3 días)
### Fase 3: Análisis de carga real (3-7 días)

Incluye herramientas concretas.

## 🛠️ Herramientas recomendadas
- CPU profiling
- Memory profiling
- Distributed tracing
- Metrics & dashboards
- Log aggregation

## 🚀 Plan de optimización priorizado

### Quick wins (0-7 días)
### Medio plazo (1-4 semanas)
### Largo plazo (arquitectura)

## ⚠️ Riesgos del sistema actual

## 📈 Conclusión

---

## SISTEMA
Arquitectura: {architecture}
Stack: {stack}
Síntomas: {symptoms}
Carga estimada: {load}
"""

prompt = PromptTemplate(
    input_variables=["architecture", "stack", "symptoms", "load"],
    template=template,
)

def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


# UI
st.set_page_config(page_title="Analizador de Performance", page_icon="⚡")
st.header("⚡ Analizador de cuellos de botella de rendimiento")

st.markdown("Describe tu sistema y detecta problemas de performance automáticamente.")

architecture = st.text_area(
    "Arquitectura del sistema",
    placeholder="Microservicios en Kubernetes con Spring Boot, PostgreSQL, Redis, Kafka..."
)

stack = st.text_input(
    "Stack tecnológico",
    placeholder="Java, Spring Boot, PostgreSQL, Kubernetes, AWS..."
)

symptoms = st.text_area(
    "Síntomas de rendimiento",
    placeholder="""
- Latencia alta en endpoints de pedidos (2-5s)
- CPU al 100% en servicio de checkout
- Timeouts intermitentes en API Gateway
- Consultas SQL lentas (>2s)
- Memory leaks en servicio de notificaciones
"""
)

load = st.text_area(
    "Carga del sistema",
    placeholder="""
- 5.000 requests/min en pico
- 200.000 usuarios activos
- 50M eventos/día
"""
)

if st.button("Analizar cuellos de botella", type="primary"):
    llm = load_llm()

    formatted_prompt = prompt.format(
        architecture=architecture,
        stack=stack,
        symptoms=symptoms,
        load=load
    )

    response = llm.invoke([HumanMessage(content=formatted_prompt)])

    st.success("Análisis completado")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar análisis",
        response.content,
        file_name="performance_analysis.md",
        mime="text/markdown"
    )