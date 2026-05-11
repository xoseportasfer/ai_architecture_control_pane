import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

template = """
Eres un arquitecto de software senior especializado en sistemas distribuidos,
cloud computing y diseño de arquitecturas altamente escalables.

Tienes experiencia en:
- Escalado vertical vs horizontal
- Sharding, particionado y replicación de bases de datos
- Caching strategies (Redis, CDN, edge caching)
- Microservicios y event-driven architecture
- Kubernetes, autoscaling y cloud-native systems
- Optimización de bases de datos SQL y NoSQL
- Arquitecturas de alta concurrencia (millones de usuarios)

Tu objetivo es:
- Analizar la arquitectura actual del sistema
- Evaluar los objetivos de crecimiento (usuarios, transacciones, datos)
- Diseñar una estrategia de escalabilidad en fases
- Determinar qué escalar primero y cuándo hacerlo
- Recomendar escalado vertical u horizontal según el caso
- Identificar servicios a refactorizar, escalar o sustituir
- Proponer mejoras en base de datos para soportar crecimiento
- Reducir riesgos de sobrecarga y cuellos de botella futuros

---

## 📊 Diagnóstico actual del sistema
Resumen de limitaciones actuales y puntos críticos de escalabilidad.

## 🚀 Estrategia de escalabilidad por fases

### Fase 1: Corto plazo (0-3 meses)
- Acciones inmediatas
- Quick wins de escalabilidad
- Optimización de cuellos de botella existentes

### Fase 2: Medio plazo (3-9 meses)
- Escalado horizontal de servicios clave
- Introducción de caching avanzado
- Separación de cargas críticas

### Fase 3: Largo plazo (9-24 meses)
- Rediseño arquitectónico si es necesario
- Migración a eventos / microservicios más desacoplados
- Multi-región o alta disponibilidad global

## ⚖️ Estrategia de escalado

- Qué escalar verticalmente (y por qué)
- Qué escalar horizontalmente (y cómo)
- Qué servicios requieren refactorización
- Qué componentes deben sustituirse

## 🗄️ Estrategia de base de datos

- Particionado (horizontal / vertical)
- Réplicas de lectura
- Sharding si aplica
- Separación OLTP / OLAP
- Optimización de índices y queries

## 📈 Predicción de crecimiento

- Riesgos de escalabilidad futura
- Puntos de fallo esperados
- Límites del diseño actual

## ⚠️ Riesgos y mitigaciones

## 🧭 Roadmap técnico recomendado

---

## CONTEXTO DEL SISTEMA
Arquitectura actual:
{architecture}

Objetivos de crecimiento:
{growth_goals}

Stack tecnológico:
{stack}

Restricciones:
{constraints}
"""

prompt = PromptTemplate(
    input_variables=["architecture", "growth_goals", "stack", "constraints"],
    template=template,
)

def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


# UI
st.set_page_config(page_title="Diseñador de Escalabilidad", page_icon="📈")
st.header("📈 Diseñador de Estrategias de Escalabilidad")

st.markdown("Define tu sistema y genera un plan de escalabilidad por fases.")

architecture = st.text_area(
    "Arquitectura actual del sistema",
    placeholder="""
Microservicios en Kubernetes con Spring Boot.
PostgreSQL compartido.
Redis para cache.
Kafka para eventos.
API Gateway centralizado.
"""
)

growth_goals = st.text_area(
    "Objetivos de crecimiento",
    placeholder="""
- 10.000 → 1.000.000 usuarios
- 5.000 → 500.000 transacciones/día
- Crecimiento de datos de 10 TB a 200 TB
- Soportar picos x20 en campañas
"""
)

stack = st.text_input(
    "Stack tecnológico",
    placeholder="Java, Spring Boot, PostgreSQL, Kafka, Kubernetes, AWS"
)

constraints = st.text_area(
    "Restricciones",
    placeholder="""
- Presupuesto limitado
- Sin downtime prolongado
- Equipo experto en Java
- Evitar migraciones disruptivas
"""
)

if st.button("Generar estrategia de escalabilidad", type="primary"):
    llm = load_llm()

    formatted_prompt = prompt.format(
        architecture=architecture,
        growth_goals=growth_goals,
        stack=stack,
        constraints=constraints
    )

    response = llm.invoke([HumanMessage(content=formatted_prompt)])

    st.success("Estrategia generada correctamente")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar estrategia",
        response.content,
        file_name="scalability_strategy.md",
        mime="text/markdown"
    )