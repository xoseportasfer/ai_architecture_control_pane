import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import datetime

# =========================================================
# LLM
# =========================================================

def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.2
    )

# =========================================================
# PROMPTS (PLATAFORMA MULTI-MÓDULO)
# =========================================================

AUDIT_PROMPT = """
Eres un Principal Software Architect.

Realiza una auditoría técnica completa del sistema:

- arquitectura
- acoplamiento
- cohesión
- escalabilidad
- resiliencia
- seguridad
- observabilidad
- deuda técnica

STACK:
{tech_stack}

ARQUITECTURA:
{architecture}

PROBLEMAS:
{context}

Devuelve:
- score global (0-100)
- riesgos críticos
- anti-patterns
- recomendaciones priorizadas
"""

MIGRATION_PROMPT = """
Diseña migración Monolito → Microservicios.

STACK:
{tech_stack}

SISTEMA:
{context}

Devuelve:
- bounded contexts
- servicios candidatos
- orden de extracción
- riesgos
- estrategia strangler pattern
- estrategia de datos
"""

OBSERVABILITY_PROMPT = """
Diseña estrategia de observabilidad:

STACK:
{tech_stack}

SISTEMA:
{context}

Incluye:
- métricas (RED/USE)
- logs
- trazas
- herramientas (Prometheus, Grafana, OpenTelemetry)
- alertas críticas
"""

RESILIENCE_PROMPT = """
Diseña estrategia de resiliencia:

STACK:
{tech_stack}

SISTEMA:
{context}

Incluye:
- circuit breakers
- retries
- timeouts
- bulkheads
- fallbacks
- SLO/SLI
"""

GOVERNANCE_PROMPT = """
Define estándares arquitectónicos enterprise:

STACK:
{tech_stack}

SISTEMA:
{context}

Incluye:
- naming conventions
- logging standards
- API standards
- testing rules
- deployment rules
- forbidden patterns
"""

# =========================================================
# LLM WRAPPER
# =========================================================

def run_llm(prompt_template, tech_stack, context, architecture="N/A"):
    llm = load_llm()

    prompt = PromptTemplate(
        input_variables=["tech_stack", "context", "architecture"],
        template=prompt_template
    )

    formatted = prompt.format(
        tech_stack=tech_stack,
        context=context,
        architecture=architecture
    )

    response = llm.invoke([HumanMessage(content=formatted)])
    return response.content

# =========================================================
# UI
# =========================================================

st.set_page_config(
    page_title="AI Architecture Transformation Platform",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ AI Architecture Transformation Platform")

st.caption("Plataforma de transformación y gobierno arquitectónico con IA")

# =========================================================
# INPUT GLOBAL
# =========================================================

col1, col2 = st.columns(2)

with col1:
    tech_stack = st.text_area(
        "Stack tecnológico",
        placeholder="Python, FastAPI, PostgreSQL, Redis, Docker, AWS"
    )

with col2:
    architecture = st.selectbox(
        "Arquitectura actual",
        ["Monolito", "Microservicios", "Event-driven", "Híbrida"]
    )

context = st.text_area(
    "Descripción del sistema / problemas",
    height=180,
    placeholder="""
Sistema de backend con problemas de escalabilidad,
acoplamiento elevado y latencias en producción.
"""
)

# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 Auditoría",
    "🧭 Migración",
    "📊 Observabilidad",
    "🛡️ Resiliencia",
    "🏛️ Estándares"
])

# =========================================================
# AUDITORÍA
# =========================================================

with tab1:
    if st.button("Ejecutar auditoría"):
        result = run_llm(AUDIT_PROMPT, tech_stack, context, architecture)
        st.markdown(result)

# =========================================================
# MIGRACIÓN
# =========================================================

with tab2:
    if st.button("Generar plan de migración"):
        result = run_llm(MIGRATION_PROMPT, tech_stack, context)
        st.markdown(result)

# =========================================================
# OBSERVABILIDAD
# =========================================================

with tab3:
    if st.button("Diseñar observabilidad"):
        result = run_llm(OBSERVABILITY_PROMPT, tech_stack, context)
        st.markdown(result)

# =========================================================
# RESILIENCIA
# =========================================================

with tab4:
    if st.button("Diseñar resiliencia"):
        result = run_llm(RESILIENCE_PROMPT, tech_stack, context)
        st.markdown(result)

# =========================================================
# ESTÁNDARES
# =========================================================

with tab5:
    if st.button("Generar estándares"):
        result = run_llm(GOVERNANCE_PROMPT, tech_stack, context)
        st.markdown(result)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("## 🏛️ AI Architecture Platform")

    st.write("✔ Auditoría arquitectónica")
    st.write("✔ Migración monolito → microservicios")
    st.write("✔ Observabilidad")
    st.write("✔ Resiliencia")
    st.write("✔ Estándares enterprise")

    st.markdown("---")

    st.write("Stack:")
    st.write("- Streamlit")
    st.write("- LangChain")
    st.write("- Ollama")
    st.write("- Mistral")

    st.markdown("---")

    st.caption("Enterprise Architecture Transformation System")