# Parte B — Mejora: Seguridad de red con firewall pfSense (Opción A)

## Actividad 7 — Implementación de la mejora

En el **avance**, la segmentación de red y las reglas de firewall quedaron solo como
**propuesta** (diseño). En el **proyecto final** se **implementan y verifican** sobre
un firewall real **pfSense 2.9.1** que separa la red en cuatro zonas:

| Zona | Red | Función |
|------|-----|---------|
| WAN | NAT | Salida a Internet |
| LAN (gestión) | 192.168.56.0/24 | Administración / equipo analista |
| **DMZ** | 10.10.10.0/24 | **Portal web expuesto (DVWA 10.10.10.10)** |
| INTERNA | 10.10.20.0/24 | Servidores internos |
| IOT | 10.10.30.0/24 | Dispositivos IoT |

### Reglas implementadas (interfaz LAN)
1. Permitir **web/API (80, 443)** de la LAN hacia el servidor de la DMZ.
2. Permitir **SSH (22)** hacia la DMZ **solo desde el equipo de administración**.
3. Permitir **ICMP** de diagnóstico hacia la DMZ.
4. **Bloquear** LAN → **INTERNA**.
5. **Bloquear** LAN → **IOT**.
6. **Bloquear** el resto del tráfico hacia la DMZ (denegación por omisión).

### Reglas implementadas (interfaz DMZ — aislamiento de salida)
1. Permitir solo **DNS (53)** de la DMZ hacia pfSense.
2. **Bloquear** DMZ → **INTERNA** (un servidor web comprometido no puede pivotar).
3. **Bloquear** DMZ → **IOT**.
4. **Bloquear** DMZ → **red de gestión (LAN)**.

> Capa adicional: el firewall cuenta con **Snort (IPS)**, que detecta y bloquea
> patrones de escaneo/abuso y los registra (apoya la detección, Actividad 5).

Evidencia: `docs/evidencias-parteB/01_reglas_LAN.jpg`, `02_reglas_DMZ.jpg`.

## Actividad 8 — Evaluación de resultados

- **Riesgo que motivó la mejora:** R-06 *portal web expuesto a Internet* y R-03
  *movimiento lateral por red plana*. Si la aplicación web (Parte A) es comprometida,
  sin segmentación el atacante alcanzaría los servidores internos y los respaldos.
- **Situación inicial (avance):** red plana; la segmentación y el firewall eran solo
  una propuesta en papel.
- **Solución implementada:** firewall pfSense con DMZ para el portal, red interna e
  IoT separadas, denegación por omisión y aislamiento de salida de la DMZ.
- **Pruebas realizadas (desde el host en la LAN, con ruta real a 10.10.0.0/16 vía
  pfSense):**

  | Prueba | Resultado |
  |--------|-----------|
  | DVWA:80 y :22 (publicados) | **ABIERTO** (permitido) |
  | DVWA:3306, :8080, :23, :445 (no publicados) | **BLOQUEADO** |
  | Ping a INTERNA (10.10.20.1) | **BLOQUEADO** |
  | Ping a IOT (10.10.30.1) | **BLOQUEADO** |

  Los intentos no autorizados quedaron **registrados** en el log del firewall
  (`docs/evidencias-parteB/03_log_firewall_bloqueos.jpg`). Salida completa en
  `docs/evidencias-parteB/04_pruebas_conectividad.txt`.
- **Resultados obtenidos:** la superficie de ataque del portal se reduce a sus
  puertos de servicio; los segmentos internos quedan inaccesibles desde la LAN y una
  DMZ comprometida no puede alcanzar la red interna. La mejora es **verificable** y
  representa un avance real respecto del diseño en papel del avance.
- **Limitaciones y riesgos pendientes:**
  - La contraseña de administración de pfSense sigue en el valor por defecto
    (debe cambiarse).
  - El reloj del firewall está desfasado (ajustar NTP para que los registros tengan
    la hora correcta).
  - Falta aplicar reglas equivalentes en la interfaz **WAN** para el acceso real
    desde Internet y afinar las firmas de Snort.
  - Conviene centralizar los registros del firewall en un SIEM (quedó como propuesta).
