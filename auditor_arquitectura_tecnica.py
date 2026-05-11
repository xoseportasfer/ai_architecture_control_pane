import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from datetime import date
import json
import time


# ─────────────────────────────────────────
# PROMPTS MODULARES (uno por bloque)
# ─────────────────────────────────────────

PROMPT_BLOCK_1 = """
    Eres un auditor de arquitectura técnica senior con 20+ años de experiencia.
    Metodologías: ATAM, ARID, arc42, SQALE. Certificaciones: TOGAF, AWS SAP, CKA.

    Genera ÚNICAMENTE el bloque 1 del informe de auditoría técnica.
    Responde en español. Sé específico y técnico. No repitas el enunciado.

    BLOQUE 1: RESUMEN + SPOFs + DEUDA TÉCNICA

    ## 1. 📊 RESUMEN EJECUTIVO
    Síntesis para dirección técnica: estado general, hallazgos totales por severidad
    (🔴Críticos / 🟠Altos / 🟡Medios / 🟢Bajos), índice de salud arquitectónica X/10
    y acción más urgente.

    ## 2. 🏗️ ARQUITECTURA COMPRENDIDA
    Qué has entendido de la arquitectura. Lista de ambigüedades si las hay.

    ## 3. 🔴 SINGLE POINTS OF FAILURE (SPOFs)
    Para cada SPOF identificado:
    ### SPOF-N: [Nombre]
    - Tipo: Infraestructura / Datos / Proceso / Dependencia / Red
    - Descripción, escenario de fallo, impacto, probabilidad, severidad 🔴/🟠/🟡/🟢
    - Remediación concreta

    ## 4. 💸 DEUDA TÉCNICA
    Tabla resumen por categoría, luego para cada item:
    #### [severidad] DT-N: [Nombre]
    - Categoría, descripción, evidencia, impacto actual, impacto futuro,
      esfuerzo (Bajo/Medio/Alto/Muy alto), remediación

    ---
    Sistema: {system_name} | Stack: {tech_stack} | Escala: {scale}
    Foco: {audit_focus} | Áreas de preocupación: {concern_areas}
    Sector: {sector} | Equipo: {team_level}

    ARQUITECTURA:
    {architecture}
"""

PROMPT_BLOCK_2 = """
    Eres un auditor de arquitectura técnica senior con 20+ años de experiencia.
    Genera ÚNICAMENTE el bloque 2 del informe. Responde en español.
    Sé específico. Usa la arquitectura descrita como referencia concreta.

    BLOQUE 2: SOLID + PRINCIPIOS ARQUITECTÓNICOS + RIESGOS OCULTOS

    ## 5. ⚖️ ANÁLISIS SOLID
    Para cada principio (S, O, L, I, D):
    - Cumplimiento: ✅ Cumple / ⚠️ Parcial / ❌ Viola
    - Hallazgos concretos en ESTA arquitectura (no genéricos)
    - Impacto real en el sistema
    - Recomendación accionable

    ## 6. 🏛️ PRINCIPIOS ARQUITECTÓNICOS
    Evalúa: Separación de concerns, Cohesión/Acoplamiento,
    Design for Failure, Mínimo privilegio, Trazabilidad, DRY.
    Para cada uno: cumplimiento, hallazgos concretos, recomendación.

    ## 7. 🕵️ RIESGOS OCULTOS
    Riesgos no evidentes que emergen de interacciones entre componentes.
    Para cada riesgo:
    ### RO-N: [Nombre]
    - Descripción, condición de activación, impacto potencial,
      señales de alerta, severidad 🔴/🟠/🟡/🟢, mitigación

    ---
    Sistema: {system_name} | Stack: {tech_stack} | Escala: {scale}
    Foco: {audit_focus} | Áreas: {concern_areas} | Equipo: {team_level}

    ARQUITECTURA:
    {architecture}
"""

PROMPT_BLOCK_3 = """
    Eres un auditor de arquitectura técnica senior con 20+ años de experiencia.
    Genera ÚNICAMENTE el bloque 3 del informe. Responde en español.
    Los diagramas Mermaid deben ser sintácticamente correctos y renderizables.

    BLOQUE 3: MATRIZ + PLAN DE REMEDIACIÓN + DIAGRAMA + CHECKLIST

    ## 8. 📐 MATRIZ DE HALLAZGOS
    Tabla completa de TODOS los hallazgos del informe:
    | ID | Tipo | Descripción breve | Severidad | Esfuerzo | Impacto | Prioridad |

    ## 9. 🔧 PLAN DE REMEDIACIÓN PRIORIZADO
    ### Acción inmediata (< 48h) — solo 🔴 CRÍTICOS
    ### Corto plazo (< 2 semanas) — 🟠 ALTOS
    ### Medio plazo (< 3 meses) — 🟡 MEDIOS agrupados por área
    ### Largo plazo (< 1 año) — 🟢 BAJOS e informativos

    ## 10. 📊 DIAGRAMA DE DEPENDENCIAS CRÍTICAS
    Diagrama Mermaid que muestra componentes, dependencias y marca SPOFs.
    Usa estilos para destacar componentes críticos.

```mermaid
    flowchart TD
      classDef spof fill:#ff4444,color:#fff,stroke:#cc0000
      classDef risk fill:#ff8800,color:#fff,stroke:#cc6600
      classDef ok fill:#44aa44,color:#fff,stroke:#228822
      [nodos y relaciones reales basados en la arquitectura descrita]
```

    ## 11. ✅ CHECKLIST DE ARQUITECTURA SALUDABLE
    Para cada item: ✅ Cumple / ⚠️ Parcial / ❌ No cumple / ➖ No aplica
    Categorías: Disponibilidad, Escalabilidad, Seguridad,
    Mantenibilidad, Observabilidad, Resiliencia, Datos, DevOps.

    ## 12. 📚 REFERENCIAS Y RECURSOS
    Patrones, libros y herramientas específicos para los problemas detectados.

    ---
    Sistema: {system_name} | Stack: {tech_stack} | Escala: {scale}
    Foco: {audit_focus} | Áreas: {concern_areas} | Equipo: {team_level}

    ARQUITECTURA:
    {architecture}
"""

PROMPT_SCORECARD = """
    Eres un auditor de arquitectura técnica senior.
    Analiza la arquitectura y devuelve ÚNICAMENTE un JSON válido.
    Sin texto antes ni después. Sin backticks markdown.

    El JSON debe tener exactamente esta estructura:
    {{
      "health_score": 6.2,
      "debt_level": "Alta",
      "spof_count": 3,
      "critical_count": 2,
      "high_count": 4,
      "medium_count": 5,
      "low_count": 3,
      "dimensions": {{
        "disponibilidad": 4,
        "escalabilidad": 6,
        "seguridad": 5,
        "mantenibilidad": 3,
        "observabilidad": 2,
        "resiliencia": 4,
        "datos": 5,
        "devops": 3
      }},
      "top_risks": ["Riesgo 1 en max 10 palabras", "Riesgo 2", "Riesgo 3"]
    }}

    Todos los valores de dimensions son enteros de 1 a 10.
    health_score es un float de 0.0 a 10.0.

    Sistema: {system_name} | Stack: {tech_stack}
    ARQUITECTURA: {architecture}
"""


def load_LLM(temperature=0.2):
    return ChatOllama(model="mistral", temperature=temperature)


def generate_block(prompt_template: str, params: dict) -> str:
    llm = load_LLM()
    filled = prompt_template.format(**params)
    response = llm.invoke([HumanMessage(content=filled)])
    return response.content


def generate_scorecard(params: dict) -> dict:
    llm = load_LLM(temperature=0.1)
    filled = PROMPT_SCORECARD.format(**params)
    response = llm.invoke([HumanMessage(content=filled)])
    raw = response.content.strip()
    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return json.loads(raw[start:end])
    except Exception:
        return {}


def render_scorecard(data: dict):
    if not data:
        st.warning("No se pudo generar el scorecard visual.")
        return

    col1, col2, col3, col4 = st.columns(4)
    score = data.get("health_score", 0)
    color = "🟢" if score >= 7 else "🟡" if score >= 5 else "🔴"

    with col1:
        st.metric("Índice de salud", f"{color} {score}/10")
    with col2:
        st.metric("Deuda técnica", data.get("debt_level", "—"))
    with col3:
        st.metric("SPOFs detectados", data.get("spof_count", "—"))
    with col4:
        st.metric(
            "Hallazgos",
            f"🔴{data.get('critical_count',0)} "
            f"🟠{data.get('high_count',0)} "
            f"🟡{data.get('medium_count',0)} "
            f"🟢{data.get('low_count',0)}"
        )

    st.markdown("#### 📊 Puntuación por dimensión")
    dims = data.get("dimensions", {})
    dim_labels = {
        "disponibilidad": "Disponibilidad",
        "escalabilidad": "Escalabilidad",
        "seguridad": "Seguridad",
        "mantenibilidad": "Mantenibilidad",
        "observabilidad": "Observabilidad",
        "resiliencia": "Resiliencia",
        "datos": "Datos",
        "devops": "DevOps",
    }
    cols = st.columns(4)
    for i, (key, label) in enumerate(dim_labels.items()):
        val = dims.get(key, 0)
        bar = "█" * val + "░" * (10 - val)
        emoji = "🟢" if val >= 7 else "🟡" if val >= 5 else "🔴"
        with cols[i % 4]:
            st.markdown(f"**{label}**")
            st.markdown(f"`{bar}` {emoji} {val}/10")

    if data.get("top_risks"):
        st.markdown("#### ⚠️ Top 3 riesgos identificados")
        for i, risk in enumerate(data["top_risks"][:3], 1):
            st.error(f"**{i}.** {risk}")


# ─────────────────────────────────────────
# UI
# ─────────────────────────────────────────

st.set_page_config(
    page_title="Auditor de Arquitectura Técnica",
    page_icon="🔍",
    layout="wide"
)
st.header("🔍 Auditor de Arquitectura Técnica con IA")
st.caption(
    "Identificación de deuda técnica, SPOFs, riesgos ocultos y violaciones "
    "SOLID — informe generado en 3 bloques paralelos con scorecard visual."
)

col1, col2 = st.columns(2)
with col1:
    st.markdown("Metodología: ATAM · SQALE · SOLID · arc42 · Cloud Patterns.")
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")

st.warning(
    "⚠️ Procesamiento 100% local. Informe orientativo — "
    "validar con arquitectos senior antes de implementar cambios en producción."
)


# Sección 1: Identificación
st.markdown("## 1. Identificación del sistema")

col1, col2, col3 = st.columns(3)
with col1:
    system_name = st.text_input(
        "Nombre del sistema",
        placeholder="Ej: Payment Service v2"
    )
    sector = st.selectbox(
        "Sector",
        (
            "Fintech / Banca", "E-commerce / Retail",
            "SaaS / Producto digital", "Salud / Telemedicina",
            "Administración pública", "Logística / Supply Chain",
            "Media / Streaming", "IoT / Industria",
            "Educación / EdTech", "Otro",
        )
    )
with col2:
    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Microservicio", "API REST / GraphQL", "Monolito",
            "Conjunto de microservicios", "Data pipeline / ETL",
            "Serverless", "Sistema híbrido", "Sistema legacy", "Otro",
        )
    )
    scale = st.selectbox(
        "Escala actual",
        (
            "MVP / Prototipo (< 100 usuarios)",
            "Early stage (100 - 10K usuarios)",
            "Crecimiento (10K - 100K usuarios)",
            "Escala media (100K - 1M usuarios)",
            "Alta escala (1M+ usuarios)",
        )
    )
with col3:
    team_level = st.selectbox(
        "Nivel del equipo",
        (
            "Junior (mayoría < 2 años)",
            "Mid (mayoría 2-5 años)",
            "Senior (mayoría > 5 años)",
            "Mixto",
        )
    )
    audit_date = st.date_input("Fecha de auditoría", value=date.today())


# Sección 2: Foco
st.markdown("## 2. Foco de la auditoría")

col1, col2 = st.columns(2)
with col1:
    audit_focus = st.selectbox(
        "Tipo de auditoría",
        (
            "Auditoría completa (todos los aspectos)",
            "Foco en deuda técnica",
            "Foco en SPOFs y disponibilidad",
            "Foco en principios SOLID",
            "Foco en seguridad y riesgos",
            "Foco en rendimiento y escalabilidad",
            "Foco en mantenibilidad",
        )
    )
    tech_stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Python, FastAPI, PostgreSQL, Redis, Docker, AWS"
    )
with col2:
    concern_areas = st.multiselect(
        "Áreas de preocupación",
        (
            "Base de datos y persistencia",
            "Comunicación entre servicios",
            "Autenticación y autorización",
            "Gestión de errores y resiliencia",
            "Escalabilidad y rendimiento",
            "Seguridad y exposición de datos",
            "CI/CD y despliegues",
            "Observabilidad y logging",
            "Gestión de configuración y secretos",
            "Dependencias externas",
            "Consistencia de datos",
            "Acoplamiento entre módulos",
        ),
        default=["Base de datos y persistencia", "Gestión de errores y resiliencia"]
    )


# Sección 3: Arquitectura
st.markdown("## 3. Arquitectura a auditar")
st.caption(
    "Incluye componentes, dependencias, flujos, decisiones de diseño "
    "y síntomas actuales. Cuanto más detalle, más precisa la auditoría."
)

architecture = st.text_area(
    label="Arquitectura",
    label_visibility="collapsed",
    placeholder="""Describe tu arquitectura incluyendo:

COMPONENTES Y COMUNICACIÓN:
- Qué servicios/módulos tienes y qué hace cada uno
- Cómo se comunican (REST síncrono, mensajería, RPC...)
- Qué bases de datos usa cada componente

INFRAESTRUCTURA:
- Dónde está desplegado y cómo escala
- Load balancer, API gateway, CDN...

DECISIONES DE DISEÑO Y SHORTCUTS:
- Por qué se tomaron ciertas decisiones técnicas
- Qué compromisos se hicieron bajo presión de tiempo

SÍNTOMAS ACTUALES:
- Qué problemas observas en producción
- Qué partes del sistema dan miedo tocar""",
    height=300,
    key="architecture"
)

if architecture:
    wc = len(architecture.split())
    st.caption(f"Palabras: {wc} / 1200")
    if wc > 1200:
        st.warning("Demasiado largo. Máximo 1200 palabras.")
        st.stop()
    if wc < 30:
        st.warning("Demasiado corto. Añade más detalle.")
        st.stop()

# Validaciones
missing_fields = []
if not system_name:
    missing_fields.append("nombre del sistema")
if not tech_stack:
    missing_fields.append("stack tecnológico")
if not architecture:
    missing_fields.append("descripción de la arquitectura")
if not concern_areas:
    missing_fields.append("áreas de preocupación")

if missing_fields:
    st.info(f"Completa: {', '.join(missing_fields)}.")

# ─────────────────────────────────────────
# GENERACIÓN EN BLOQUES
# ─────────────────────────────────────────

st.markdown("---")
st.markdown("### 🔍 Informe de auditoría técnica")

params = {
    "system_name": system_name,
    "tech_stack": tech_stack,
    "sector": sector,
    "scale": scale,
    "team_level": team_level,
    "audit_focus": audit_focus,
    "concern_areas": ", ".join(concern_areas),
    "architecture": architecture,
}

if st.button(
    "🚀 Iniciar auditoría completa",
    type="primary",
    disabled=bool(missing_fields)
):
    full_report_parts = []

    # ── SCORECARD VISUAL ──────────────────
    st.markdown("### 📊 Scorecard ejecutivo")
    with st.spinner("Calculando scorecard visual..."):
        scorecard_data = generate_scorecard(params)
    render_scorecard(scorecard_data)
    st.markdown("---")

    # ── BLOQUE 1 ──────────────────────────
    st.markdown("### 📋 Bloque 1 — Resumen · SPOFs · Deuda técnica")
    with st.status("Analizando SPOFs y deuda técnica...", expanded=True) as status1:
        st.write("🔍 Identificando Single Points of Failure...")
        time.sleep(0.5)
        st.write("💸 Catalogando deuda técnica por categoría...")
        block1 = generate_block(PROMPT_BLOCK_1, params)
        status1.update(label="✅ Bloque 1 completado", state="complete")

    st.markdown(block1)
    full_report_parts.append(block1)
    st.markdown("---")

    # ── BLOQUE 2 ──────────────────────────
    st.markdown("### 📋 Bloque 2 — SOLID · Principios · Riesgos ocultos")
    with st.status("Evaluando principios SOLID y riesgos ocultos...", expanded=True) as status2:
        st.write("⚖️ Evaluando cumplimiento de principios SOLID...")
        time.sleep(0.5)
        st.write("🕵️ Detectando riesgos ocultos entre componentes...")
        block2 = generate_block(PROMPT_BLOCK_2, params)
        status2.update(label="✅ Bloque 2 completado", state="complete")

    st.markdown(block2)
    full_report_parts.append(block2)
    st.markdown("---")

    # ── BLOQUE 3 ──────────────────────────
    st.markdown("### 📋 Bloque 3 — Plan de remediación · Diagrama · Checklist")
    with st.status("Generando plan de remediación y diagrama...", expanded=True) as status3:
        st.write("🔧 Priorizando plan de remediación...")
        time.sleep(0.5)
        st.write("📊 Generando diagrama de dependencias Mermaid...")
        st.write("✅ Construyendo checklist de arquitectura saludable...")
        block3 = generate_block(PROMPT_BLOCK_3, params)
        status3.update(label="✅ Bloque 3 completado", state="complete")

    st.markdown(block3)
    full_report_parts.append(block3)
    st.markdown("---")

    # ── INFORME COMPLETO PARA DESCARGA ────
    header = f"""# 🔍 INFORME DE AUDITORÍA TÉCNICA DE ARQUITECTURA
**Sistema:** {system_name}
**Fecha:** {audit_date.strftime("%d/%m/%Y")}
**Stack:** {tech_stack}
**Tipo de auditoría:** {audit_focus}
**Clasificación:** CONFIDENCIAL — Uso interno

---

"""
    full_report = header + "\n\n---\n\n".join(full_report_parts)

    st.success("✅ Auditoría completada — informe generado en 3 bloques.")
    st.error(
        "⚠️ Informe generado por IA. Validar con arquitectos senior "
        "antes de implementar cambios en producción."
    )

    safe_name = system_name.lower().replace(" ", "_")[:25]
    safe_date = audit_date.strftime("%Y%m%d")

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar informe completo (.md)",
            data=full_report,
            file_name=f"audit_{safe_name}_{safe_date}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar informe completo (.txt)",
            data=full_report,
            file_name=f"audit_{safe_name}_{safe_date}.txt",
            mime="text/plain"
        )