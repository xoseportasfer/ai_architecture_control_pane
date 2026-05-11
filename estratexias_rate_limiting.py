import streamlit as st
from langchain import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage


template = """
Eres un arquitecto de software senior experto en diseño de APIs, sistemas distribuidos
y protección contra sobrecarga, abuso y DDoS.

Tienes experiencia en:
- Rate limiting y throttling
- Algoritmos: token bucket, leaky bucket, sliding window
- Redis para rate limiting distribuido
- API Gateways (Kong, NGINX, Spring Cloud Gateway, AWS API Gateway)
- Arquitecturas multi-tenant
- Seguridad de APIs (API Keys, JWT, OAuth2)

Tu objetivo es:
- Diseñar una estrategia completa de rate limiting
- Definir límites por IP, usuario, API key, endpoint y tenant
- Recomendar algoritmos adecuados
- Proponer implementación con Redis
- Definir respuestas HTTP 429 estándar
- Proteger el sistema sin afectar usuarios legítimos

---

## 🚦 Estrategia global
Resumen del enfoque general de rate limiting.

## 🧩 Estrategia por niveles

### Rate limiting por IP
- Algoritmo recomendado
- Límites

### Rate limiting por usuario
- JWT / sesión
- Límites dinámicos

### Rate limiting por API Key
- Tiering (free, pro, enterprise)

### Rate limiting por endpoint
- Endpoints críticos vs no críticos

### Rate limiting por tenant
- Multi-tenant isolation

## ⚙️ Algoritmos recomendados
- Token Bucket
- Sliding Window
- Leaky Bucket

## 🧠 Implementación técnica
- Redis keys
- Middleware en API Gateway
- Estrategia distribuida

## 🚨 Respuesta de error

HTTP 429:
{{
  "error": "rate_limit_exceeded",
  "message": "Too many requests",
  "retry_after": 30
}}

Headers:
- Retry-After
- X-RateLimit-Limit
- X-RateLimit-Remaining

---

## CONTEXTO

API:
{api_description}

Endpoints:
{endpoints}

Clientes:
{clients}

Uso:
{usage_patterns}

Stack:
{stack}
"""

prompt = PromptTemplate(
    input_variables=["api_description", "endpoints", "clients", "usage_patterns", "stack"],
    template=template,
)


def load_llm():
    return ChatOllama(model="mistral", temperature=0.2)


# UI
st.set_page_config(page_title="Rate Limiting Designer", page_icon="🚦")
st.header("🚦 Generador de Rate Limiting y Throttling")

api_description = st.text_area("Descripción de la API")
endpoints = st.text_area("Endpoints")
clients = st.text_area("Tipos de clientes")
usage_patterns = st.text_area("Patrones de uso")
stack = st.text_input("Stack tecnológico")

if st.button("Generar estrategia", type="primary"):
    llm = load_llm()

    formatted_prompt = prompt.format(
        api_description=api_description,
        endpoints=endpoints,
        clients=clients,
        usage_patterns=usage_patterns,
        stack=stack,
    )

    response = llm.invoke([HumanMessage(content=formatted_prompt)])

    st.success("Estrategia generada")
    st.markdown(response.content)

    st.download_button(
        "📥 Descargar",
        response.content,
        file_name="rate_limiting_strategy.md",
        mime="text/markdown",
    )