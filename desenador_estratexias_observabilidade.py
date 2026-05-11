import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto de software senior especializado en observabilidad,
SRE (Site Reliability Engineering) y sistemas distribuidos en producción.

Tienes experiencia en:
- Métricas (Prometheus, Grafana)
- Logs centralizados (ELK, Loki)
- Tracing distribuido (Jaeger, OpenTelemetry)
- APM (Datadog, New Relic)
- Alerting y on-call (PagerDuty, Opsgenie)
- SLIs, SLOs y SLAs
- Diseño de sistemas resilientes

Tu objetivo es:
- Diseñar una estrategia completa de observabilidad para el sistema
- Definir métricas críticas (RED / USE / Golden Signals)
- Proponer logging estructurado y centralización
- Diseñar trazas distribuidas end-to-end
- Recomendar herramientas adecuadas al stack
- Definir dashboards clave en Grafana u otras herramientas
- Proponer alertas críticas (CPU, latencia, errores, saturación)
- Diseñar estrategia de on-call y respuesta a incidentes

---

## 📊 Estrategia de observabilidad global
Resumen de la estrategia general del sistema.

## 📈 Métricas (Metrics)
- Métricas RED (Rate, Errors, Duration)
- Métricas USE (Utilization, Saturation, Errors)
- Métricas de negocio

## 🪵 Logs
- Tipo de logs (estructurados vs no estructurados)
- Correlación con trace_id
- Estrategia de centralización (ELK / Loki)

## 🔍 Tracing distribuido
- Flujo end-to-end
- Propagación de contexto
- OpenTelemetry / Jaeger

## 🧰 Herramientas recomendadas
Para cada herramienta:
- Por qué encaja
- Rol dentro del sistema

## 📊 Dashboards clave
- Dashboard de sistema
- Dashboard de negocio
- Dashboard de errores
- Dashboard de latencia
- Dashboard de infraestructura

## 🚨 Alertas críticas
- Condiciones de alerta
- Severidad
- Acción recomendada

## 📞 Estrategia de on-call
- Rotación
- Escalado
- Runbooks
- Gestión de incidentes

---

## CONTEXTO

Stack tecnológico:
{stack}

Arquitectura:
{architecture}

Tipo de sistema:
{system_type}

Escala:
{scale}

Problemas actuales:
{problems}
"""


prompt = PromptTemplate(
    input_variables=[
        "stack",
        "architecture",
        "system_type",
        "scale",
        "problems",
    ],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


st.set_page_config(page_title="Observability Designer", page_icon="📊")
st.header("📊 Diseñador de Estrategias de Observabilidad")

st.caption("Diseña métricas, logs, trazas, alertas y estrategia SRE completa")

col1, col2 = st.columns(2)

with col1:
    system_type = st.selectbox(
        "Tipo de sistema",
        ["Microservicios", "Monolito", "Serverless", "Event-driven", "Híbrido"]
    )

    scale = st.selectbox(
        "Escala",
        ["Pequeña", "Media", "Alta escala", "Global / Enterprise"]
    )

with col2:
    stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Spring Boot, Kubernetes, AWS, Redis, Kafka"
    )

architecture = st.text_area(
    "Arquitectura del sistema",
    placeholder="Describe servicios, APIs, bases de datos, colas, etc."
)

problems = st.text_area(
    "Problemas actuales de observabilidad",
    placeholder="Ej: No sabemos dónde falla el sistema, logs dispersos, falta tracing..."
)

missing = []
if not stack:
    missing.append("stack")
if not architecture:
    missing.append("arquitectura")

if missing:
    st.info(f"Completa: {', '.join(missing)}")

if st.button("Generar estrategia", type="primary", disabled=bool(missing)):
    llm = load_llm()

    prompt_formatted = prompt.format(
        stack=stack,
        architecture=architecture,
        system_type=system_type,
        scale=scale,
        problems=problems or "No especificados",
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Estrategia de observabilidad generada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar estrategia",
        response.content,
        file_name="observability_strategy.md",
        mime="text/markdown"
    )