 ### 🧭 Enfoque general
La estrategia global recomendada para el sistema es implementar una solución centralizada de gestión de secretos que proporcione seguridad, rotación automática y auditoría de accesos a los mismos. Se recomienda utilizar un gestor de secretos como Vault o AWS Secrets Manager para almacenar y administrar todos los secretos del sistema.

### 🛠️ Herramienta recomendada
- Herramienta principal: Vault
- Justificación: Vault es una solución de gestión de secretos abierta y flexible que ofrece seguridad, rotación automática y auditoría de accesos a los secretos. Además, se integra con Kubernetes y AWS.
- Alternativas: AWS Secrets Manager, Doppler, SOPS

### 🔄 Rotación de secretos
- Frecuencia recomendada: Semanal o mensual según la importancia del secreto
- Automatización: Se puede automatizar mediante webhooks o integraciones con CI/CD
- Riesgos si no se rota: Los secretos podrían ser comprometidos en caso de una brecha de seguridad

### 🚀 Inyección en runtime
- Método recomendado (env vars, sidecars, agents, CSI drivers): Se recomienda utilizar sidecars para inyectar los secretos en runtime. Esto permite evitar exposición en logs o builds y proporciona una solución flexible que se adapta a diferentes entornos.

### 📊 Auditoría y trazabilidad
- Qué registrar: Todas las operaciones de lectura, escritura y eliminación de secretos, así como los usuarios que realizan estas operaciones
- Herramientas recomendadas: Vault audit logs y AWS CloudTrail
- Alertas de seguridad: Se pueden configurar alertas para detectar posibles ataques o anomalías en la gestión de secretos

### ⚠️ Riesgos detectados
- Secretos hardcodeados: Se han detectado secretos hardcodeados en repositorios legacy. Es necesario realizar una auditoría exhaustiva para identificarlos y migrarlos a un gestor de secretos centralizado.
- Exposición en CI/CD: Los secretos están visibles en pipelines de Jenkins, lo que representa un riesgo de exposición en caso de una brecha de seguridad. Se recomienda utilizar técnicas como tokenización o cifrado para proteger los secretos durante el despliegue.
- Falta de segregación por entorno: No hay control granular sobre quién puede acceder a los secretos en cada entorno (desarrollo, staging, producción). Se recomienda implementar políticas de acceso basadas en roles para garantizar que solo los usuarios autorizados puedan acceder a los secretos correspondientes.

### 🧹 Plan de remediación
- Cómo eliminar secretos hardcodeados: Se recomienda utilizar técnicas como tokenización o cifrado para proteger los secretos durante el despliegue y luego migrarlos a un gestor de secretos centralizado.
- Migración progresiva a gestor de secretos: Se puede realizar una migración progresiva, comenzando por los servicios más críticos y después pasando a los demás.
- Cambios en pipelines: Se recomienda utilizar técnicas como tokenización o cifrado para proteger los secretos durante el despliegue y luego integrar un gestor de secretos centralizado en las pipelines.

### 🧪 Estrategia por entornos
#### Desarrollo
- Estrategia: Se recomienda utilizar técnicas como tokenización o cifrado para proteger los secretos durante el despliegue y luego integrar un gestor de secretos centralizado en las pipelines. Además, se puede configurar políticas de acceso basadas en roles para garantizar que solo los usuarios autorizados puedan acceder a los secretos correspondientes.

#### Staging
- Estrategia: Se recomienda utilizar técnicas como tokenización o cifrado para proteger los secretos durante el despliegue y luego integrar un gestor de secretos centralizado en las pipelines. Además, se puede configurar políticas de acceso basadas en roles para garantizar que solo los usuarios autorizados puedan acceder a los secretos correspondientes.

#### Producción
- Estrategia: Se recomienda utilizar un gestor de secretos centralizado como Vault o AWS Secrets Manager para almacenar y administrar todos los secretos del sistema. Además, se puede configurar políticas de acceso basadas en roles para garantizar que solo los usuarios autorizados puedan acceder a los secretos correspondientes.