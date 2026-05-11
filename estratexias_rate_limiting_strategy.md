 Este documento describe una estrategia global de rate limiting para una API de marketplace global con millones de usuarios activos. La API permite gestión de productos, creación de pedidos, procesamiento de pagos, sistema de recomendaciones en tiempo real y consultas de analítica.

**Estrategia global:**
- Implementar rate limiting para controlar el tráfico de la API y protegerla contra sobrecarga, abuso y DDoS.
- Definir límites por IP, usuario, API key, endpoint y tenant.
- Recomendar algoritmos adecuados (Token Bucket, Sliding Window, Leaky Bucket).
- Proponer implementación con Redis.
- Definir respuestas HTTP 429 estándar.
- Proteger el sistema sin afectar usuarios legítimos.

**Estrategia por niveles:**

1. **Rate limiting por IP:**
   - Algoritmo recomendado: Token Bucket.
   - Límites: Dependerá de la capacidad del servidor y el tráfico esperado por IP.

2. **Rate limiting por usuario:**
   - JWT / sesión: Controlar el número de solicitudes por sesión o token.
   - Límites dinámicos: Pueden ser definidos en función del nivel de acceso del usuario (free, pro, enterprise).

3. **Rate limiting por API Key:**
   - Tiering (free, pro, enterprise): Los usuarios con diferentes niveles de acceso tendrán límites de solicitudes diferentes.

4. **Rate limiting por endpoint:**
   - Endpoints críticos vs no críticos: Los endpoints críticos tendrán límites más estrictos que los no críticos.

5. **Rate limiting por tenant:**
   - Multi-tenant isolation: Cada tenant tendrá su propio límite de solicitudes.

**Algoritmos recomendados:**
- Token Bucket: Es un algoritmo simple y eficiente para controlar el tráfico en tiempo real.
- Sliding Window: Es útil para controlar el tráfico en intervalos de tiempo específicos.
- Leaky Bucket: Es una solución efectiva para controlar el tráfico en términos de volumen.

**Implementación técnica:**
- Redis keys: Utilizar claves de Redis para almacenar los tokens y contadores de solicitudes.
- Middleware en API Gateway: Implementar middleware en el API Gateway (Kong, NGINX, Spring Cloud Gateway, AWS API Gateway) para controlar el tráfico.
- Estrategia distribuida: Utilizar una estrategia distribuida para controlar el tráfico en varios servidores.

**Respuesta de error:**
HTTP 429:
{
  "error": "rate_limit_exceeded",
  "message": "Too many requests",
  "retry_after": 30
}

Headers:
- Retry-After
- X-RateLimit-Limit
- X-RateLimit-Remaining

**Contexto:**
API: API de marketplace global con millones de usuarios activos.
Clientes: Usuarios web, app móvil, partners B2B, bots de scraping y sistemas internos.
Uso: 80% del tráfico en lectura de productos, picos de tráfico en checkout, scraping agresivo en endpoints públicos, consultas masivas a /recommendations, uso intensivo de analytics por sistemas internos y bots generando tráfico irregular en búsqueda.
Stack: Spring Boot, Spring Cloud Gateway, Redis, Kubernetes, AWS, Kafka.