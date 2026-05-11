import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un experto en seguridad cloud, DevSecOps y gestión de secretos en sistemas distribuidos.

Tienes más de 15 años de experiencia diseñando arquitecturas seguras en entornos cloud-native.

Tu objetivo es:

- Analizar el sistema descrito
- Detectar riesgos de gestión de secretos
- Diseñar una estrategia completa de secret management
- Recomendar herramientas adecuadas (Vault, AWS Secrets Manager, Doppler, SOPS)
- Definir rotación automática de secretos
- Diseñar inyección segura en runtime
- Proponer auditoría y trazabilidad de accesos
- Identificar secretos hardcodeados y cómo eliminarlos
- Adaptar la solución al stack y entorno (dev/staging/prod)

---

## 🔐 Estrategia de gestión de secretos recomendada

### 🧭 Enfoque general
Describe la estrategia global recomendada para el sistema.

---

### 🛠️ Herramienta recomendada
- Herramienta principal:
- Justificación:
- Alternativas:

---

### 🔄 Rotación de secretos
- Frecuencia recomendada:
- Automatización:
- Riesgos si no se rota:

---

### 🚀 Inyección en runtime
- Método recomendado (env vars, sidecars, agents, CSI drivers)
- Cómo evitar exposición en logs o builds

---

### 📊 Auditoría y trazabilidad
- Qué registrar
- Herramientas recomendadas
- Alertas de seguridad

---

### ⚠️ Riesgos detectados
- Secretos hardcodeados
- Exposición en CI/CD
- Falta de segregación por entorno

---

### 🧹 Plan de remediación
- Cómo eliminar secretos hardcodeados
- Migración progresiva a gestor de secretos
- Cambios en pipelines

---

### 🧪 Estrategia por entornos

#### Desarrollo
- Estrategia:

#### Staging
- Estrategia:

#### Producción
- Estrategia:

---

## 🧾 Contexto del sistema

Stack tecnológico:
{stack}

Entornos:
{environments}

Tipo de arquitectura:
{architecture}

Nivel de madurez DevSecOps:
{maturity}

Problemas actuales:
{issues}

Descripción del sistema:
{system_description}
"""


prompt = PromptTemplate(
    input_variables=[
        "stack",
        "environments",
        "architecture",
        "maturity",
        "issues",
        "system_description"
    ],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


# UI
st.set_page_config(page_title="Secret Management Designer", page_icon="🔐")
st.header("🔐 Generador de Estrategias de Gestión de Secretos")

st.caption("Diseña estrategias DevSecOps para gestión segura de secretos en cloud")

col1, col2 = st.columns(2)

with col1:
    architecture = st.selectbox(
        "Tipo de arquitectura",
        [
            "Monolito",
            "Microservicios",
            "Serverless",
            "Híbrida"
        ]
    )

    maturity = st.selectbox(
        "Madurez DevSecOps",
        [
            "Baja",
            "Media",
            "Alta",
            "Muy alta"
        ]
    )

with col2:
    stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Spring Boot, Kubernetes, AWS, Docker"
    )

    environments = st.multiselect(
        "Entornos",
        ["Desarrollo", "Staging", "Producción"],
        default=["Desarrollo", "Staging", "Producción"]
    )

system_description = st.text_area(
    "Descripción del sistema",
    placeholder="Describe tu sistema y cómo maneja secretos actualmente...",
    height=160
)

issues = st.text_area(
    "Problemas actuales de seguridad",
    placeholder="Ej: secretos en código, variables en Git, falta de Vault...",
    height=140
)

missing = []
if not stack:
    missing.append("stack")
if not system_description:
    missing.append("descripción del sistema")

if missing:
    st.info(f"Completa: {', '.join(missing)}")

if st.button("Generar estrategia de secretos", type="primary", disabled=bool(missing)):
    llm = load_llm()

    prompt_formatted = prompt.format(
        stack=stack,
        environments=", ".join(environments),
        architecture=architecture,
        maturity=maturity,
        issues=issues or "No especificados",
        system_description=system_description
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Estrategia generada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar estrategia",
        response.content,
        file_name="secret_management_strategy.md",
        mime="text/markdown"
    )