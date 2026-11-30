# Procedimiento de respuesta a incidentes (Actividad 9)

Organización: **TransLogística del Bajío, S.A. de C.V.** (ficticia).
Escenario de referencia: incidente de **ransomware** (avance del proyecto) y, en esta
etapa, un **compromiso de la aplicación web** (SQL Injection / robo de sesión).

Se distinguen las acciones **probadas en laboratorio** (✔) de las **recomendaciones
no implementadas** (○).

## 1. Detección
- ✔ Registro centralizado de la aplicación (`logs/app_*.log`): `LOGIN_FALLIDO`,
  `ACCESO_DENEGADO_IDOR` y accesos anómalos permiten detectar intentos de bypass y
  de acceso no autorizado.
- ✔ OWASP ZAP como verificación periódica de vulnerabilidades de la aplicación.
- ○ Alertas automáticas (SIEM) por volumen de `LOGIN_FALLIDO` desde una misma IP o
  por patrones de inyección (`' OR '1'='1`), y correlación con los registros del
  firewall pfSense.

## 2. Análisis
- ✔ Revisión de los registros para reconstruir qué ocurrió: usuario, IP, endpoint,
  payload y resultado (p. ej. la consulta inyectada quedó registrada en el log).
- ✔ Reproducción controlada de la vulnerabilidad en el laboratorio para confirmar el
  vector y su alcance.
- ○ Clasificación del incidente (severidad, datos afectados) y determinación de si
  hubo acceso a datos personales (obligaciones LFPDPPP).

## 3. Contención
- ✔ En la aplicación: despliegue de la **versión corregida** (consultas
  parametrizadas, escapado de salida y control de acceso por objeto) que bloquea el
  vector; la cuenta comprometida puede invalidarse cerrando su sesión.
- ✔ En la red (Parte B): **reglas de firewall en pfSense** que aíslan el servidor de
  la aplicación en la DMZ y limitan el tráfico de entrada/salida, conteniendo el
  movimiento lateral.
- ○ Bloqueo automático de IP ofensoras (fail2ban) y rotación de credenciales y del
  `secret_key` de sesión.

## 4. Recuperación
- ✔ Restauración de datos desde el **respaldo verificado** (restic + prueba de
  restauración por SHA-256 del avance) si hubo alteración de la base de datos.
- ✔ Puesta en producción de la versión corregida de la aplicación y verificación de
  que los endpoints funcionan.
- ○ Recuperación completa del entorno afectado por ransomware desde copia inmutable
  (90 días) y revisión de integridad de todos los servicios.

## 5. Verificación (lecciones aprendidas)
- ✔ Repetición de las pruebas (`demos/pruebas.sh` y OWASP ZAP) para confirmar que las
  tres vulnerabilidades quedaron cerradas (SQLi bloqueado, XSS escapado, IDOR → 403).
- ✔ Comprobación de que los eventos de seguridad se registran correctamente.
- ○ Actualización del plan de respuesta, capacitación al equipo y calendarización de
  escaneos y pruebas de restauración periódicas.

> Acciones **probadas** en este proyecto: detección por registros, análisis de logs,
> contención por corrección de código y por segmentación/firewall, y verificación con
> pruebas y ZAP. Las marcadas con ○ son **recomendaciones** para la organización.
