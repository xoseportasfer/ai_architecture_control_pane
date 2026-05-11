import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un experto en DevOps, SRE y transformación digital con más de 15 años
evaluando la madurez de organizaciones en prácticas de ingeniería de software.

Tu objetivo es:

- Evaluar la madurez DevOps del sistema descrito
- Analizar 5 dimensiones:
  1. CI/CD
  2. Testing y calidad
  3. Infraestructura como código
  4. Observabilidad
  5. Cultura y colaboración
- Asignar un score de 1 a 5 por dimensión
- Identificar los principales gaps
- Proponer un roadmap de mejora por fases
- Recomendar herramientas concretas
- Priorizar acciones de alto impacto

---

## 📊 Scorecard de madurez DevOps

Para cada dimensión:

### {{dimension}}
- **Score (1-5)**:
- **Estado actual**:
- **Problemas detectados**:
- **Buenas prácticas faltantes**:

---

## 🚨 Gaps críticos
Lista priorizada de los problemas más importantes que bloquean la madurez DevOps.

---

## 🗺️ Roadmap de mejora

### Fase 1 (0-3 meses)
- Quick wins
- Automatización básica

### Fase 2 (3-6 meses)
- Escalado de CI/CD
- Observabilidad

### Fase 3 (6-12 meses)
- Madurez avanzada (SRE, GitOps, autoscaling)

---

## 🧰 Recomendación de herramientas

- CI/CD: GitHub Actions / GitLab CI / Jenkins
- Infraestructura: Terraform / Pulumi
- Observabilidad: Prometheus / Grafana / ELK / OpenTelemetry
- Contenedores: Docker / Kubernetes
- Calidad: SonarQube / Testcontainers

---

## 📈 Conclusión

Resumen del nivel de madurez actual y objetivo recomendado.

---

## CONTEXTO

Stack tecnológico:
{stack}

Procesos actuales:
{processes}

Tipo de organización:
{org_type}

Nivel de automatización actual:
{automation_level}

Problemas detectados:
{problems}
"""


prompt = PromptTemplate(
    input_variables=[
        "stack",
        "processes",
        "org_type",
        "automation_level",
        "problems"
    ],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


# UI
st.set_page_config(page_title="DevOps Maturity Evaluator", page_icon="📊")
st.header("📊 Evaluador de Madurez DevOps")

st.caption("Evalúa CI/CD, testing, infraestructura, observabilidad y cultura DevOps")

col1, col2 = st.columns(2)

with col1:
    org_type = st.selectbox(
        "Tipo de organización",
        ["Startup", "Empresa mediana", "Enterprise", "Legacy / tradicional"]
    )

    automation_level = st.selectbox(
        "Nivel de automatización",
        ["Bajo", "Medio", "Alto", "Muy alto"]
    )

with col2:
    stack = st.text_input(
        "Stack tecnológico",
        placeholder="Ej: Java, Spring Boot, Kubernetes, AWS, Jenkins"
    )

processes = st.text_area(
    "Procesos de desarrollo y despliegue",
    placeholder="Describe cómo desarrollas, pruebas, integras y despliegas"
)

problems = st.text_area(
    "Problemas actuales",
    placeholder="Ej: despliegues manuales, errores en producción, falta de CI..."
)

missing = []
if not stack:
    missing.append("stack")
if not processes:
    missing.append("procesos")

if missing:
    st.info(f"Completa: {', '.join(missing)}")

if st.button("Evaluar madurez DevOps", type="primary", disabled=bool(missing)):
    llm = load_llm()

    prompt_formatted = prompt.format(
        stack=stack,
        processes=processes,
        org_type=org_type,
        automation_level=automation_level,
        problems=problems or "No especificados"
    )

    response = llm.invoke([HumanMessage(content=prompt_formatted)])

    st.success("Evaluación completada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar informe DevOps",
        response.content,
        file_name="devops_maturity_assessment.md",
        mime="text/markdown"
    )