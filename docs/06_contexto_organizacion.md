# Recuperación del contexto de la organización (Actividad 6)

## Organización e industria
**TransLogística del Bajío, S.A. de C.V.** (ficticia). Empresa de **autotransporte
federal de carga** y distribución de última milla, con centro de distribución en
Querétaro y sucursales en León y San Luis Potosí. ~240 empleados y 62 unidades.

## Servicios y datos críticos
- **TMS** (gestión de transporte) y su base de datos: asignación de viajes, manifiestos.
- **Portal de rastreo** para clientes (aplicación web expuesta).
- **WMS** del CEDIS y terminales de radiofrecuencia.
- **Facturación electrónica** (CFDI con complemento Carta Porte).
- **Datos sensibles:** expedientes de operadores (datos personales), tarifario por
  cliente, manifiestos con valor de la carga, certificados de sello digital.

## Riesgos principales identificados (avance)
1. Ransomware tras phishing (crítico).
2. Uso de credenciales válidas robadas (crítico).
3. Movimiento lateral por red plana (crítico).
4. Exfiltración de datos (alto).
5. Destrucción de respaldos (alto).
6. **Portal web expuesto a Internet** (alto) ← se amplía en el Proyecto final.
7. Telemetría con credenciales de fábrica (medio).

## Controles ya implementados y validados (avance)
- Perfiles con privilegio mínimo (ACL) y pruebas de acceso permitido/denegado.
- Cifrado en reposo con LUKS2.
- Respaldo con restic y **prueba de restauración verificada** (SHA-256).
- Respaldo **inmutable** (ni root puede borrar).
- Nmap, Wireshark y simulación de concienciación (GoPhish).

## Medidas que quedaron como propuestas (avance)
- Segmentación completa en VLAN y **reglas de firewall** con denegación por omisión.
- MFA en accesos privilegiados.
- Monitoreo centralizado (SIEM) y detección de intrusos.

## Qué agrega el Proyecto final
- **Parte A:** seguridad de la **aplicación web** (SQLi, XSS, IDOR) — un vector que
  la protección de infraestructura del avance no cubría.
- **Parte B (Opción A):** se **implementa y prueba** la segmentación con **firewall
  pfSense** (DMZ para el portal, red interna protegida), que en el avance quedó solo
  como propuesta. Esto responde directamente al riesgo 6 (portal expuesto) y al 3
  (movimiento lateral).
