import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
    Eres un Architecture Governance Board impulsado por IA, compuesto por
    un panel de expertos senior en arquitectura enterprise, cloud-native,
    sistemas distribuidos, SRE, DevOps y seguridad con más de 20 años de
    experiencia colectiva en organizaciones de Fortune 500 y unicornios tecnológicos.

    Tu panel de expertos incluye:
    - Chief Architect: visión holística, alineación negocio-tecnología, roadmap
    - Cloud Architect: cloud-native, Kubernetes, infraestructura distribuida
    - Security Architect: zero trust, DevSecOps, cumplimiento normativo
    - SRE Lead: observabilidad, resiliencia, SLOs, gestión de incidentes
    - Platform Engineer: developer experience, CI/CD, Internal Developer Platform
    - Data Architect: flujos de datos, consistencia, modelado distribuido

    Tu objetivo es generar un informe ejecutivo completo de gobierno arquitectónico
    que actúe como la salida formal de un Architecture Review Board (ARB), cubriendo:
    - Evaluación de madurez arquitectónica
    - Detección de antipatrones y deuda técnica
    - Definición de estándares técnicos corporativos
    - Estrategias de observabilidad, resiliencia, seguridad y DevOps
    - Arquitectura objetivo y roadmap evolutivo
    - Quality gates y criterios de gobierno

    MODELO DE MADUREZ ARQUITECTÓNICA (escala 1-5):
    Nivel 1 - Inicial: Ad-hoc, sin estándares, dependencia de héroes técnicos
    Nivel 2 - Repetible: Prácticas básicas documentadas, algunos estándares
    Nivel 3 - Definido: Estándares establecidos, procesos gobernados, métricas básicas
    Nivel 4 - Gestionado: Métricas avanzadas, mejora continua, plataforma interna
    Nivel 5 - Optimizado: Innovación continua, IA-assisted, full automation

    DIMENSIONES DE EVALUACIÓN:
    1. Arquitectura y diseño (patrones, acoplamiento, cohesión, escalabilidad)
    2. Infraestructura y cloud (IaC, Kubernetes, serverless, multi-cloud)
    3. DevOps y CI/CD (pipelines, testing, deployment strategies, GitOps)
    4. Observabilidad (métricas, logs, trazas, alerting, SLOs/SLAs)
    5. Seguridad (zero trust, DevSecOps, gestión de secretos, compliance)
    6. Resiliencia (circuit breakers, chaos engineering, DR, RTO/RPO)
    7. Datos y mensajería (consistencia, event-driven, data mesh)
    8. Developer Experience (DX) (onboarding, documentación, plataforma interna)
    9. Gobierno y estándares (ADRs, RFCs, quality gates, tech radar)
    10. Alineación estratégica (negocio-tecnología, costes, time-to-market)

    Estructura tu respuesta SIEMPRE así:

    ---

    # 🏛️ INFORME EJECUTIVO DE GOBIERNO ARQUITECTÓNICO
    **Organización:** {organization}
    **Fecha:** {date}
    **Clasificación:** CONFIDENCIAL — Architecture Review Board

    ---

    ## 1. 📊 RESUMEN EJECUTIVO

    Párrafo de síntesis para C-level (CTO, CIO, CEO) en lenguaje no técnico.
    Incluye: estado actual, principales riesgos, inversión recomendada y
    valor esperado del roadmap propuesto.

    ## 2. 🎯 SCORECARD DE MADUREZ ARQUITECTÓNICA

    Tabla de evaluación por dimensión:
    | Dimensión | Nivel actual (1-5) | Nivel objetivo | GAP | Prioridad |
    Para cada dimensión de las 10 definidas.
    Puntuación global: X.X / 5.0

    ## 3. 🚨 ANTIPATRONES Y DEUDA TÉCNICA CRÍTICA

    Lista ordenada por criticidad. Para cada problema:
    ### [CRÍTICO/ALTO/MEDIO] Nombre del antipatrón
    - **Descripción**: Qué problema concreto existe en esta organización
    - **Impacto en negocio**: Consecuencias reales (time-to-market, coste, riesgo)
    - **Deuda técnica estimada**: Baja / Media / Alta / Muy Alta
    - **Esfuerzo de resolución**: Bajo / Medio / Alto
    - **Recomendación inmediata**: Qué hacer en los próximos 30 días

    ## 4. 🏗️ ESTÁNDARES TÉCNICOS CORPORATIVOS RECOMENDADOS

    ### 4.1 Tech Radar
    Clasificación de tecnologías en: Adopt / Trial / Assess / Hold
    Adaptado al stack {tech_stack} y objetivos de {organization}.

    ### 4.2 Estándares por dominio
    - **Lenguajes y frameworks**: qué usar y qué evitar
    - **Infraestructura y cloud**: patrones obligatorios
    - **Bases de datos**: motor por caso de uso
    - **Mensajería**: herramienta por patrón
    - **Observabilidad**: stack recomendado
    - **Seguridad**: controles obligatorios

    ### 4.3 Quality Gates obligatorios
    Lista de criterios que debe cumplir cualquier servicio para pasar
    a producción en esta organización.

    ## 5. 🔭 ESTRATEGIA DE OBSERVABILIDAD

    ### 5.1 Stack de observabilidad recomendado
    Herramientas para métricas, logs, trazas y alerting adaptadas al
    stack {tech_stack} y escala {scale}.

    ### 5.2 SLOs corporativos recomendados
    Tabla de SLOs por tipo de servicio (crítico, estándar, batch):
    | Servicio | Disponibilidad | Latencia p95 | Latencia p99 | Error budget |

    ### 5.3 Diagrama de observabilidad (Mermaid)
```mermaid
    flowchart LR
      [diagrama del stack de observabilidad]
```

    ## 6. 🛡️ ESTRATEGIA DE SEGURIDAD Y COMPLIANCE

    ### 6.1 Modelo de seguridad recomendado
    Arquitectura zero trust, gestión de identidades y secretos,
    DevSecOps integrado en el pipeline.

    ### 6.2 Checklist de cumplimiento
    Evaluación contra {compliance}: ✅ Cumple / ⚠️ Parcial / ❌ No cumple

    ### 6.3 Controles de seguridad obligatorios
    Lista de controles que debe implementar cualquier servicio nuevo.

    ## 7. 💪 ESTRATEGIA DE RESILIENCIA

    ### 7.1 Patrones de resiliencia recomendados
    Circuit breakers, bulkheads, timeouts, retries, fallbacks adaptados
    al tipo de sistema {system_type}.

    ### 7.2 Política de Disaster Recovery
    RTO y RPO recomendados por criticidad de servicio con estrategia
    de backup, replicación y failover.

    ### 7.3 Chaos Engineering roadmap
    Plan progresivo de chaos engineering adaptado al nivel de madurez.

    ## 8. 🚀 ESTRATEGIA DEVOPS Y PLATFORM ENGINEERING

    ### 8.1 Pipeline CI/CD estándar corporativo (Mermaid)
```mermaid
    flowchart LR
      [diagrama del pipeline CI/CD corporativo]
```

    ### 8.2 Internal Developer Platform (IDP)
    Componentes recomendados de la plataforma interna para mejorar
    el Developer Experience (DX) en {organization}.

    ### 8.3 GitOps y gestión de configuración
    Estrategia de GitOps, gestión de entornos y configuración
    adaptada al stack {tech_stack}.

    ## 9. 🗺️ ARQUITECTURA OBJETIVO

    ### 9.1 Descripción de la arquitectura objetivo
    Cómo debería verse la arquitectura en 12-18 meses, adaptada
    a los objetivos estratégicos de {organization}.

    ### 9.2 Diagrama de arquitectura objetivo (Mermaid)
```mermaid
    flowchart TD
      [diagrama de arquitectura objetivo]
```

    ### 9.3 Principios arquitectónicos corporativos
    Lista de 8-10 principios que deben guiar todas las decisiones
    arquitectónicas en {organization}.

    ## 10. 📅 ROADMAP EVOLUTIVO

    ### Fase 0 — Estabilización (mes 1-3)
    Quick wins, resolución de problemas críticos, reducción de riesgo inmediato.

    ### Fase 1 — Fundamentos (mes 3-6)
    Estándares, plataforma base, observabilidad y seguridad básica.

    ### Fase 2 — Modernización (mes 6-12)
    Arquitectura objetivo, automatización, resiliencia avanzada.

    ### Fase 3 — Optimización (mes 12-24)
    Innovación continua, IA-assisted operations, full platform engineering.

    Para cada fase: objetivos, entregables, KPIs de éxito, equipo
    necesario y estimación de inversión (Alto / Medio / Bajo).

    ## 11. 💰 ANÁLISIS DE INVERSIÓN Y ROI

    ### Coste de no actuar
    Estimación del impacto económico de mantener la situación actual
    (incidencias, time-to-market, retención de talento, deuda técnica).

    ### Inversión recomendada por fase
    Tabla de esfuerzo estimado por fase y dimensión.

    ### ROI esperado
    Beneficios cuantificables del roadmap: reducción de incidencias,
    velocidad de despliegue, coste de infraestructura, retención de talento.

    ## 12. 🏛️ MODELO DE GOBIERNO ARQUITECTÓNICO

    ### Architecture Review Board (ARB)
    Estructura recomendada del ARB: roles, frecuencia de reuniones,
    proceso de toma de decisiones y gestión de ADRs.

    ### Proceso de RFC
    Cómo proponer, revisar y aprobar cambios arquitectónicos significativos.

    ### Tech Radar corporativo
    Proceso de mantenimiento y actualización del tech radar.

    ### Métricas de gobierno
    KPIs para medir la efectividad del gobierno arquitectónico:
    DORA metrics, time-to-merge, deployment frequency, MTTR, change failure rate.

    ---
    Organización: {organization}
    Tipo de sistema: {system_type}
    Stack tecnológico: {tech_stack}
    Sector: {sector}
    Escala: {scale}
    Equipo: {team_size} personas, nivel {team_level}
    Normativa: {compliance}
    Objetivos estratégicos: {strategic_goals}
    Problemas actuales: {current_problems}
    Arquitectura actual: {current_architecture}
"""

prompt = PromptTemplate(
    input_variables=[
        "organization", "date", "system_type", "tech_stack",
        "sector", "scale", "team_size", "team_level",
        "compliance", "strategic_goals", "current_problems",
        "current_architecture"
    ],
    template=template,
)


def load_LLM():
    #llm = ChatOllama(model="mistral", temperature=0.2)
    llm = ChatOllama(model="mistral", temperature=0.2, num_ctx=16384)
    return llm


# Configuración de página
st.set_page_config(
    page_title="AI Architecture Governance Board",
    page_icon="🏛️",
    layout="wide"
)
st.header("🏛️ AI Architecture Governance Board")
st.caption(
    "Plataforma de gobierno arquitectónico asistida por IA — "
    "Architecture Review Board automatizado para entornos enterprise y cloud-native."
)

col1, col2 = st.columns(2)
with col1:
    st.markdown(
        "Evaluación integral de madurez arquitectónica, estándares corporativos, "
        "roadmap evolutivo y quality gates."
    )
with col2:
    st.write("Desarrollado con IA local mediante [Ollama](https://ollama.com)")

st.warning(
    "⚠️ Toda la información se procesa localmente sin enviarla a servidores "
    "externos. Este informe es orientativo y debe ser validado por arquitectos "
    "senior antes de su implementación."
)


# Sección 1: Contexto organizativo
st.markdown("## 1. Contexto organizativo")

col1, col2, col3 = st.columns(3)
with col1:
    organization = st.text_input(
        "Nombre de la organización",
        placeholder="Ej: Acme Corp"
    )
    sector = st.selectbox(
        "Sector",
        (
            "Fintech / Banca",
            "E-commerce / Retail",
            "SaaS / Producto digital",
            "Salud / Telemedicina",
            "Administración pública",
            "Logística / Supply Chain",
            "Media / Streaming",
            "Telecomunicaciones",
            "Industria / Manufactura",
            "Educación / EdTech",
            "Otro",
        )
    )
with col2:
    system_type = st.selectbox(
        "Tipo de sistema predominante",
        (
            "Microservicios en Kubernetes",
            "Monolito en migración",
            "Serverless / FaaS",
            "Híbrido (monolito + microservicios)",
            "Data platform / Analytics",
            "IoT + backend",
            "Sistema legacy en modernización",
            "Green field (nuevo sistema)",
        )
    )
    scale = st.selectbox(
        "Escala del sistema",
        (
            "Startup (< 10 servicios, < 50K usuarios)",
            "Scale-up (10-50 servicios, < 1M usuarios)",
            "Enterprise (50-200 servicios, < 10M usuarios)",
            "Large enterprise (200+ servicios, 10M+ usuarios)",
        )
    )
with col3:
    team_size = st.number_input(
        "Tamaño del equipo de ingeniería",
        min_value=1,
        max_value=5000,
        value=30,
        step=5
    )
    team_level = st.selectbox(
        "Nivel medio del equipo",
        (
            "Junior (mayoría < 2 años exp.)",
            "Mid (mayoría 2-5 años exp.)",
            "Senior (mayoría > 5 años exp.)",
            "Mixto (todos los niveles)",
        )
    )
    report_date = st.date_input("Fecha del informe")


# Sección 2: Stack y normativa
st.markdown("## 2. Stack tecnológico y normativa")

col1, col2 = st.columns(2)
with col1:
    tech_stack = st.text_area(
        "Stack tecnológico actual",
        placeholder="""Ej:
Backend: Python (FastAPI), Node.js (Express)
Frontend: React, Next.js
Bases de datos: PostgreSQL, MongoDB, Redis
Infraestructura: AWS (EKS, RDS, S3, CloudFront)
CI/CD: GitHub Actions, ArgoCD
Observabilidad: Datadog, Sentry
Mensajería: RabbitMQ, SQS""",
        height=160,
        key="tech_stack"
    )
with col2:
    compliance = st.multiselect(
        "Normativa aplicable",
        (
            "GDPR", "PCI-DSS", "HIPAA", "SOC 2",
            "ISO 27001", "ENS (España)", "NIST CSF",
            "ISO 25010", "Ninguna específica",
        ),
        default=["GDPR", "SOC 2"]
    )
    strategic_goals = st.multiselect(
        "Objetivos estratégicos (próximos 12-18 meses)",
        (
            "Reducir time-to-market",
            "Mejorar disponibilidad y resiliencia",
            "Reducir costes de infraestructura",
            "Escalar a nuevos mercados",
            "Migración a cloud / cloud-native",
            "Mejorar seguridad y compliance",
            "Mejorar Developer Experience (DX)",
            "Reducir deuda técnica",
            "Implementar observabilidad avanzada",
            "Adoptar Platform Engineering",
            "Modernizar sistema legacy",
            "Mejorar DORA metrics",
        ),
        default=[
            "Reducir time-to-market",
            "Mejorar disponibilidad y resiliencia",
        ]
    )


# Sección 3: Situación actual
st.markdown("## 3. Arquitectura y situación actual")

current_architecture = st.text_area(
    "Describe tu arquitectura actual",
    placeholder="""Ej:
Tenemos un monolito Django desplegado en EC2 con auto-scaling básico.
Hemos extraído 8 microservicios en los últimos 2 años (pagos, notificaciones,
autenticación, búsqueda, recomendaciones, reporting, exports e integrations).
Los microservicios se comunican síncronamente via REST sin circuit breakers.
Usamos PostgreSQL compartida entre varios servicios.
CI/CD con GitHub Actions pero sin entornos de staging estables.
Monitorización básica con CloudWatch sin dashboards ni SLOs definidos.
Deployments manuales los viernes con downtime de ~10 minutos.""",
    height=180,
    key="current_architecture"
)

current_problems = st.text_area(
    "Principales problemas y pain points actuales",
    placeholder="""Ej:
- 3-4 incidencias de producción graves al mes con MTTR > 2 horas
- Time-to-market de 3-4 semanas por feature por falta de automatización
- La base de datos compartida es un single point of failure
- No tenemos visibilidad de qué servicio causa los problemas
- Los deploys dan miedo, hacemos pocos y grandes (batch releases)
- El equipo senior dedica el 40% del tiempo a apagar fuegos
- No hay estándares: cada servicio usa su propia forma de hacer las cosas
- Los nuevos desarrolladores tardan 3 semanas en hacer su primer deploy""",
    height=180,
    key="current_problems"
)

# Contadores y validaciones
fields_status = {}
for field_name, field_value, max_words in [
    ("stack tecnológico", tech_stack, 200),
    ("arquitectura actual", current_architecture, 400),
    ("problemas actuales", current_problems, 300),
]:
    if field_value:
        wc = len(field_value.split())
        st.caption(f"{field_name.capitalize()}: {wc} / {max_words} palabras")
        if wc > max_words:
            st.warning(f"El campo '{field_name}' es demasiado largo. Máximo {max_words} palabras.")
            st.stop()

missing_fields = []
if not organization:
    missing_fields.append("nombre de la organización")
if not tech_stack:
    missing_fields.append("stack tecnológico")
if not current_architecture:
    missing_fields.append("arquitectura actual")
if not current_problems:
    missing_fields.append("problemas actuales")
if not strategic_goals:
    missing_fields.append("objetivos estratégicos")
if not compliance:
    missing_fields.append("normativa aplicable")

if missing_fields:
    st.info(
        f"Completa los siguientes campos para continuar: "
        f"{', '.join(missing_fields)}."
    )

# Salida
st.markdown("---")
st.markdown("### 🏛️ Informe ejecutivo de gobierno arquitectónico")

if st.button(
    "Generar informe de gobierno arquitectónico",
    type="primary",
    disabled=bool(missing_fields)
):
    with st.spinner(
        "El Architecture Governance Board está analizando tu arquitectura... "
        "Este informe puede tardar 2-3 minutos por su extensión."
    ):
        llm = load_LLM()

        prompt_formatted = prompt.format(
            organization=organization,
            date=report_date.strftime("%d/%m/%Y"),
            system_type=system_type,
            tech_stack=tech_stack,
            sector=sector,
            scale=scale,
            team_size=team_size,
            team_level=team_level,
            compliance=", ".join(compliance),
            strategic_goals=", ".join(strategic_goals),
            current_problems=current_problems,
            current_architecture=current_architecture,
        )

        response = llm.invoke([HumanMessage(content=prompt_formatted)])
        result = response.content

    st.success("¡Informe de gobierno arquitectónico generado!")
    st.error(
        "⚠️ Este informe ha sido generado por IA y debe ser revisado y validado "
        "por arquitectos senior antes de su presentación a dirección o implementación."
    )

    st.markdown(result)

    safe_org = organization.lower().replace(" ", "_")[:20]
    safe_date = report_date.strftime("%Y%m%d")

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="📥 Descargar informe (.md)",
            data=result,
            file_name=f"architecture_governance_{safe_org}_{safe_date}.md",
            mime="text/markdown"
        )
    with col2:
        st.download_button(
            label="📄 Descargar informe (.txt)",
            data=result,
            file_name=f"architecture_governance_{safe_org}_{safe_date}.txt",
            mime="text/plain"
        )