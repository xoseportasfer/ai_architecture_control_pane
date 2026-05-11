import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# LLM CORE
# =========================================================

def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)

# =========================================================
# AGENT ROUTER
# =========================================================

AGENTS = {
    "Auditor Arquitectónico": "audit",
    "Diseñador Arquitectura Objetivo": "target_arch",
    "Migración Monolito → Microservicios": "migration",
    "Observabilidad": "observability",
    "Resiliencia": "resilience",
    "Seguridad": "security",
    "ADRs": "adr",
    "Deuda Técnica": "tech_debt"
}

# =========================================================
# PROMPTS
# =========================================================

PROMPTS = {

"audit": """
Eres un Staff Architect.

Analiza arquitectura:
{context}

Evalúa:
- acoplamiento
- cohesión
- escalabilidad
- resiliencia
- observabilidad
- riesgos críticos

Devuelve:
- score 0-100
- top 10 problemas
- recomendaciones priorizadas
""",

"migration": """
Diseña migración monolito → microservicios.

Sistema:
{context}

Incluye:
- bounded contexts
- orden de extracción
- riesgos
- strangler pattern
- estrategia de datos
""",

"target_arch": """
Diseña arquitectura objetivo completa.

Sistema:
{context}

Incluye:
- capas
- servicios
- comunicación
- datos
- evolución desde estado actual
""",

"observability": """
Diseña estrategia de observabilidad.

Sistema:
{context}

Incluye:
- métricas (RED/USE)
- logs
- trazas
- alertas
- herramientas (Prometheus, Grafana, OpenTelemetry)
""",

"resilience": """
Diseña resiliencia:

Sistema:
{context}

Incluye:
- circuit breakers
- retries
- timeouts
- bulkheads
- fallbacks
""",

"security": """
Diseña arquitectura de seguridad:

Sistema:
{context}

Incluye:
- IAM
- secrets
- threat model
- OWASP
- zero trust
""",

"adr": """
Genera ADR profesional.

Sistema:
{context}

Incluye:
- contexto
- opciones
- trade-offs
- decisión
- consecuencias
""",

"tech_debt": """
Evalúa deuda técnica arquitectónica.

Sistema:
{context}

Incluye:
- hotspots
- módulos críticos
- deuda estructural
- plan de refactorización
"""
}

# =========================================================
# ENGINE
# =========================================================

def run_agent(agent_key, context):
    llm = load_llm()

    prompt = PromptTemplate(
        input_variables=["context"],
        template=PROMPTS[agent_key]
    )

    formatted = prompt.format(context=context)

    response = llm.invoke([HumanMessage(content=formatted)])
    return response.content

# =========================================================
# UI
# =========================================================

st.set_page_config(page_title="AI Architecture Control Plane", layout="wide")

st.title("🏛️ AI Architecture Control Plane")

st.caption("Plataforma de gobierno arquitectónico con IA (nivel Staff Architect)")

# =========================================================
# INPUT
# =========================================================

context = st.text_area(
    "Describe tu sistema / arquitectura",
    height=200,
    placeholder="""
Microservicios en Python con FastAPI, PostgreSQL y Redis en AWS.
Problemas de latencia, acoplamiento y escalabilidad...
"""
)

agent = st.selectbox("Selecciona módulo de análisis", list(AGENTS.keys()))

# =========================================================
# EXECUTION
# =========================================================

if st.button("🚀 Ejecutar análisis"):

    result = run_agent(AGENTS[agent], context)

    st.markdown("## 📊 Resultado")
    st.markdown(result)

# =========================================================
# SIDEBAR (PRODUCT THINKING)
# =========================================================

with st.sidebar:
    st.markdown("## 🧠 AI Architecture Platform")

    st.write("✔ Auditoría")
    st.write("✔ Migración")
    st.write("✔ Observabilidad")
    st.write("✔ Resiliencia")
    st.write("✔ Seguridad")
    st.write("✔ ADRs")
    st.write("✔ Deuda técnica")

    st.markdown("---")

    st.caption("Staff Engineer / Principal Architect Tooling")