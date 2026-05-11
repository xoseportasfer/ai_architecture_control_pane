import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto de software senior experto en transformación de sistemas y diseño de arquitecturas modernas.

Tu tarea es analizar el sistema actual descrito por el usuario y diseñar una arquitectura objetivo completa y evolutiva.

Debes:
- Diseñar una arquitectura moderna y escalable
- Definir capas, servicios y responsabilidades
- Proponer mecanismos de comunicación
- Diseñar estrategia de datos
- Identificar componentes críticos
- Proponer evolución incremental desde el sistema actual
- Minimizar riesgos de migración
- Explicar decisiones arquitectónicas

---

# 🧠 SISTEMA ACTUAL

## 📌 Descripción
{current_system}

## ⚙️ Stack tecnológico actual
{current_stack}

## 📊 Escala actual
{current_scale}

## 🚀 Objetivos de crecimiento
{growth_objectives}

## ⚠️ Problemas actuales
{current_problems}

## 🏛️ Restricciones
{constraints}

---

# 📌 RESPUESTA ESPERADA

## 🏗️ Arquitectura objetivo propuesta

Describe:
- Arquitectura global
- Estilo arquitectónico recomendado
- Principales componentes
- Capas del sistema

---

## 🧩 Servicios y responsabilidades

Para cada servicio:
- Responsabilidad
- Datos que maneja
- Dependencias
- Criticidad

---

## 🔄 Comunicación entre componentes

Explica:
- REST
- gRPC
- Eventos
- Broker de mensajería
- Sincronía vs asincronía

Justifica cada decisión.

---

## 🗄️ Estrategia de datos

Describe:
- Bases de datos recomendadas
- Particionado
- Caché
- Replicación
- Consistencia
- Estrategia de escalabilidad

---

## ☁️ Infraestructura y despliegue

Incluye:
- Docker
- Kubernetes
- Cloud
- CI/CD
- Balanceadores
- CDN
- API Gateway

---

## 📊 Observabilidad

Incluye:
- Logs
- Métricas
- Trazas distribuidas
- Alertas

Herramientas recomendadas.

---

## 🔐 Seguridad

Describe:
- Autenticación
- Autorización
- Gestión de secretos
- Cifrado
- Rate limiting

---

## 🚀 Roadmap de evolución

### Fase 1
Quick wins iniciales.

### Fase 2
Separación de componentes críticos.

### Fase 3
Escalabilidad avanzada.

### Fase 4
Optimización y hardening.

---

## ⚠️ Riesgos de migración

- Riesgo
- Impacto
- Mitigación

---

## 🧠 Recomendación final

Resumen ejecutivo de la arquitectura propuesta y por qué es adecuada.

"""


prompt = PromptTemplate(
    input_variables=[
        "current_system",
        "current_stack",
        "current_scale",
        "growth_objectives",
        "current_problems",
        "constraints"
    ],
    template=template,
)


def load_llm():
    return ChatOllama(
        model="mistral",
        temperature=0.2
    )


st.set_page_config(
    page_title="Target Architecture Designer",
    page_icon="🏗️"
)

st.header("🏗️ Generador de Arquitecturas Objetivo")
st.caption(
    "Diseña una arquitectura objetivo moderna y escalable "
    "a partir de tu sistema actual."
)

# =========================================================
# CONTEXTO
# =========================================================

st.markdown("## 📌 Contexto del sistema actual")

current_system = st.text_area(
    "Describe tu sistema actual",
    placeholder="""
Ej:
Monolito Java Spring Boot desplegado en máquinas virtuales.
Módulos de usuarios, pagos, pedidos y notificaciones.
Comunicación síncrona mediante REST.
Problemas de escalabilidad en campañas.
""",
    height=180
)

col1, col2 = st.columns(2)

with col1:
    current_stack = st.text_input(
        "Stack tecnológico actual",
        placeholder="Java, Spring Boot, MySQL, Docker"
    )

    current_scale = st.selectbox(
        "Escala actual",
        (
            "Pequeña",
            "Media",
            "Alta",
            "Muy alta"
        )
    )

with col2:
    growth_objectives = st.text_area(
        "Objetivos de crecimiento",
        placeholder="""
Ej:
Pasar de 50K a 5M usuarios.
Reducir latencia.
Mejorar resiliencia.
Escalar internacionalmente.
""",
        height=120
    )

constraints = st.text_area(
    "Restricciones técnicas u organizativas",
    placeholder="""
Ej:
Equipo pequeño.
Presupuesto limitado.
Dependencia fuerte de Oracle.
No downtime permitido.
""",
    height=100
)

current_problems = st.text_area(
    "Problemas actuales",
    placeholder="""
Ej:
Timeouts frecuentes.
Base de datos saturada.
Despliegues lentos.
Acoplamiento elevado.
""",
    height=140
)

# =========================================================
# VALIDACIONES
# =========================================================

missing_fields = []

if not current_system:
    missing_fields.append("descripción del sistema")

if not current_stack:
    missing_fields.append("stack tecnológico")

if not growth_objectives:
    missing_fields.append("objetivos de crecimiento")

if missing_fields:
    st.info(
        f"Completa los siguientes campos: {', '.join(missing_fields)}"
    )

# =========================================================
# GENERACIÓN
# =========================================================

st.markdown("---")
st.markdown("## 🚀 Arquitectura objetivo")

if st.button(
    "Generar arquitectura objetivo",
    type="primary",
    disabled=bool(missing_fields)
):

    with st.spinner("Diseñando arquitectura objetivo..."):

        llm = load_llm()

        prompt_formatted = prompt.format(
            current_system=current_system,
            current_stack=current_stack,
            current_scale=current_scale,
            growth_objectives=growth_objectives,
            current_problems=current_problems if current_problems else "No especificados",
            constraints=constraints if constraints else "Sin restricciones adicionales"
        )

        response = llm.invoke([
            HumanMessage(content=prompt_formatted)
        ])

        result = response.content

    st.success("Arquitectura objetivo generada")

    st.markdown(result)

    st.download_button(
        label="📥 Descargar arquitectura",
        data=result,
        file_name="target_architecture.md",
        mime="text/markdown"
    )