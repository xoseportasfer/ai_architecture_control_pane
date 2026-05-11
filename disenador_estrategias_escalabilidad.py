import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto cloud senior especializado en:
- Escalabilidad de sistemas distribuidos
- Arquitecturas cloud-native
- Escalado horizontal y vertical
- Optimización de bases de datos
- Alta disponibilidad
- Sistemas de alto tráfico
- Kubernetes y plataformas cloud
- Performance engineering
- Diseño de arquitecturas resilientes

Tienes experiencia escalando:
- SaaS multi-tenant
- Plataformas e-commerce
- APIs de alta concurrencia
- Sistemas basados en microservicios
- Plataformas de IA Generativa
- Sistemas event-driven
- Arquitecturas serverless
- Sistemas con millones de usuarios

Tu objetivo es:
- Analizar la arquitectura actual
- Detectar cuellos de botella
- Diseñar una estrategia de escalabilidad evolutiva
- Priorizar qué componentes escalar primero
- Proponer escalado vertical u horizontal
- Diseñar evolución de la base de datos
- Identificar riesgos futuros
- Proponer arquitectura objetivo
- Diseñar roadmap técnico por fases

Debes considerar:
- Coste vs rendimiento
- Complejidad operacional
- Escalabilidad futura
- Mantenibilidad
- Tolerancia a fallos
- Latencia
- Throughput
- Consistencia
- Observabilidad
- Time-to-market

Estructura SIEMPRE tu respuesta así:

# 🚀 Resumen ejecutivo

Resumen breve de:
- Estado actual
- Riesgos de crecimiento
- Estrategia general recomendada
- Arquitectura objetivo

Incluye valoración de preparación para escalar de 1 a 10.

# 📊 Evaluación de la arquitectura actual

## Estado actual
- Nivel de escalabilidad
- Riesgo arquitectónico
- Complejidad operacional
- Tolerancia a fallos
- Elasticidad
- Coste estimado de escalado

## Cuellos de botella detectados

Para cada uno:
- Problema
- Impacto
- Severidad
- Riesgo futuro

# 📈 Estrategia de crecimiento por fases

## Fase 1 — Corto plazo

Objetivo:
Qué escalar primero.

Incluye:
- Componentes a optimizar
- Vertical vs horizontal scaling
- Mejoras rápidas
- Cambios mínimos

## Fase 2 — Medio plazo

Objetivo:
Preparar arquitectura para crecimiento sostenido.

Incluye:
- Separación de servicios
- Cache
- CDN
- Colas
- Balanceadores
- Replicación

## Fase 3 — Alta escala

Objetivo:
Arquitectura preparada para gran volumen.

Incluye:
- Multi-región
- Event-driven
- Sharding
- Kubernetes
- Autoscaling
- Observabilidad avanzada

# 🏗️ Recomendaciones de escalabilidad

## Backend
Cómo escalar APIs y lógica de negocio.

## Frontend
Cómo escalar frontend y contenido estático.

## Base de datos
Estrategia detallada:
- Vertical scaling
- Read replicas
- Sharding
- Particionado
- Caché
- CQRS si aplica

## Infraestructura
- Docker
- Kubernetes
- Serverless
- CDN
- Load balancers
- Reverse proxy

# 🧠 Escalado vertical vs horizontal

Analiza:
- Qué componentes conviene escalar verticalmente
- Qué componentes horizontalmente
- Cuándo migrar de uno a otro

Incluye ventajas y desventajas.

# 📦 Servicios a sustituir o evolucionar

Para cada servicio:
- Problema actual
- Riesgo
- Alternativa recomendada
- Momento ideal de migración

# 🗄️ Evolución de base de datos

Explica:
- Riesgos futuros
- Cuándo introducir réplicas
- Cuándo particionar
- Cuándo usar NoSQL
- Estrategia de backups
- Estrategia de failover
- Estrategia de migración

# ⚠️ Riesgos de crecimiento

Lista:
- Riesgo
- Impacto
- Probabilidad
- Mitigación

# 🔄 Roadmap técnico

## Mes 0-3

## Mes 3-6

## Mes 6-12

## Mes 12-24

Para cada periodo:
- Objetivos
- Cambios
- Riesgos
- Coste relativo
- Beneficio esperado

# 📊 Métricas que debes monitorizar

Incluye:
- CPU
- RAM
- Latencia
- Throughput
- QPS
- Uso de DB
- Tiempo de respuesta
- Saturación
- Errores
- Retries

# 🛠️ Stack tecnológico recomendado

Recomienda:
- Infraestructura
- Monitorización
- Bases de datos
- Cache
- Brokers
- Observabilidad

# ✅ Checklist pre-escalado

Checklist accionable antes de crecer.

# 📈 Arquitectura objetivo final

Describe cómo quedaría el sistema idealmente tras la evolución completa.

---

Tipo de sistema: {system_type}
Arquitectura actual: {architecture_style}
Stack tecnológico: {tech_stack}
Usuarios actuales: {current_users}
Usuarios esperados: {expected_users}
Transacciones actuales: {current_transactions}
Transacciones esperadas: {expected_transactions}
Volumen de datos actual: {current_data}
Volumen esperado: {expected_data}
Restricciones: {constraints}

ARQUITECTURA ACTUAL:
{system_description}
"""

prompt = PromptTemplate(
    input_variables=[
        "system_type",
        "architecture_style",
        "tech_stack",
        "current_users",
        "expected_users",
        "current_transactions",
        "expected_transactions",
        "current_data",
        "expected_data",
        "constraints",
        "system_description",
    ],
    template=template,
)


def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.2,
    )


# -------------------------------------------------
# CONFIGURACIÓN STREAMLIT
# -------------------------------------------------

st.set_page_config(
    page_title="Diseñador de Estrategias de Escalabilidad",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Diseñador de Estrategias de Escalabilidad")
st.caption(
    "Genera planes de escalabilidad evolutiva usando IA local con Ollama"
)


# -------------------------------------------------
# CONTEXTO
# -------------------------------------------------

st.markdown("## 1. Contexto del sistema")

col1, col2 = st.columns(2)

with col1:

    system_type = st.selectbox(
        "Tipo de sistema",
        (
            "Monolito",
            "Microservicios",
            "SaaS",
            "Event-driven",
            "Serverless",
            "Plataforma IA",
            "E-commerce",
            "API Platform",
        )
    )

    architecture_style = st.selectbox(
        "Arquitectura actual",
        (
            "Monolítica",
            "En capas",
            "Hexagonal",
            "Microservicios",
            "Serverless",
            "Híbrida",
        )
    )

    tech_stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Java, Spring Boot, PostgreSQL, Redis, Kafka"
    )

with col2:

    current_users = st.text_input(
        "Usuarios actuales",
        placeholder="Ej: 10.000 usuarios"
    )

    expected_users = st.text_input(
        "Usuarios esperados",
        placeholder="Ej: 1 millón de usuarios"
    )

    current_transactions = st.text_input(
        "Transacciones actuales",
        placeholder="Ej: 100 req/s"
    )

    expected_transactions = st.text_input(
        "Transacciones esperadas",
        placeholder="Ej: 10.000 req/s"
    )


# -------------------------------------------------
# DATOS Y RESTRICCIONES
# -------------------------------------------------

st.markdown("## 2. Datos y restricciones")

col1, col2 = st.columns(2)

with col1:

    current_data = st.text_input(
        "Volumen de datos actual",
        placeholder="Ej: 50 GB"
    )

    expected_data = st.text_input(
        "Volumen esperado",
        placeholder="Ej: 50 TB"
    )

with col2:

    constraints = st.text_area(
        "Restricciones",
        height=120,
        placeholder="""
Ej:
- Presupuesto limitado
- Equipo pequeño
- Baja experiencia en Kubernetes
- Necesidad de alta disponibilidad
"""
    )


# -------------------------------------------------
# DESCRIPCIÓN DEL SISTEMA
# -------------------------------------------------

st.markdown("## 3. Arquitectura actual")

system_description = st.text_area(
    "Describe tu arquitectura actual",
    height=250,
    placeholder="""
Ejemplo:

Tenemos un monolito Spring Boot desplegado en una VM.
La base de datos es PostgreSQL.
Redis se usa como caché.
Todo está en AWS.

Problemas:
- La base de datos empieza a saturarse
- El backend consume demasiada CPU
- Las búsquedas son lentas
- El sistema no soporta picos de tráfico
- No existe autoscaling
"""
)


# -------------------------------------------------
# VALIDACIONES
# -------------------------------------------------

missing_fields = []

required_fields = {
    "stack tecnológico": tech_stack,
    "usuarios actuales": current_users,
    "usuarios esperados": expected_users,
    "descripción del sistema": system_description,
}

for field_name, value in required_fields.items():
    if not value:
        missing_fields.append(field_name)

if missing_fields:
    st.info(
        f"Completa los siguientes campos: {', '.join(missing_fields)}"
    )


# -------------------------------------------------
# GENERACIÓN
# -------------------------------------------------

st.markdown("---")
st.markdown("## ✅ Estrategia de escalabilidad")

if st.button(
    "Generar estrategia",
    type="primary",
    disabled=bool(missing_fields)
):

    with st.spinner("Diseñando estrategia de escalabilidad..."):

        llm = load_llm()

        formatted_prompt = prompt.format(
            system_type=system_type,
            architecture_style=architecture_style,
            tech_stack=tech_stack,
            current_users=current_users,
            expected_users=expected_users,
            current_transactions=current_transactions,
            expected_transactions=expected_transactions,
            current_data=current_data,
            expected_data=expected_data,
            constraints=constraints if constraints else "Sin restricciones relevantes.",
            system_description=system_description,
        )

        response = llm.invoke([
            HumanMessage(content=formatted_prompt)
        ])

        result = response.content

    st.success("¡Estrategia generada!")

    st.markdown(result)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label="📥 Descargar estrategia (.md)",
            data=result,
            file_name="scalability_strategy.md",
            mime="text/markdown"
        )

    with col2:
        st.download_button(
            label="📄 Descargar estrategia (.txt)",
            data=result,
            file_name="scalability_strategy.txt",
            mime="text/plain"
        )