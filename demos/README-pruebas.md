# Pruebas de las vulnerabilidades (Parte A, Actividad 2 y 4)

Cada vulnerabilidad se documenta con: componente afectado, descripción,
procedimiento de prueba, resultado observado y riesgo/impacto. Todas las pruebas
se realizan **únicamente** sobre esta aplicación de laboratorio.

Apps: vulnerable en `http://127.0.0.1:5000`, corregida en `http://127.0.0.1:5001`.
Script automatizado: `bash demos/pruebas.sh`.

---

## 1. SQL Injection — `POST /login`

- **Componente/endpoint:** formulario de inicio de sesión (`/login`).
- **Descripción:** la consulta SQL se construye concatenando la entrada del usuario
  (`"... WHERE usuario = '%s' AND password = '%s'" % (usuario, password)`). Una
  entrada con comillas altera la estructura de la consulta.
- **Procedimiento de prueba (manual):**
  1. Abrir `http://127.0.0.1:5000`.
  2. Usuario: `' OR '1'='1' --`  ·  Contraseña: cualquier cosa.
  3. Enviar.
  - Con `curl`:
    ```bash
    curl -s -c ck.txt -o /dev/null -w "%{http_code} %{redirect_url}\n" \
      --data-urlencode "usuario=' OR '1'='1' --" --data-urlencode "password=x" \
      http://127.0.0.1:5000/login
    curl -s -b ck.txt http://127.0.0.1:5000/panel | grep Bienvenido
    ```
- **Resultado observado (vulnerable):** la consulta queda
  `... WHERE usuario = '' OR '1'='1' --' AND password = 'x'`; devuelve el primer
  usuario y se inicia sesión como **admin** sin conocer la contraseña (HTTP 302 → `/panel`).
- **Riesgo e impacto:** bypass de autenticación, acceso a cuentas ajenas, lectura o
  modificación de la base de datos y posible exfiltración de datos. Severidad **crítica**.

---

## 2. Cross-Site Scripting (XSS) reflejado — `GET /buscar?q=`

- **Componente/endpoint:** búsqueda (`/buscar`).
- **Descripción:** el valor de `q` se inserta directamente en el HTML de respuesta
  sin escaparlo, por lo que el navegador ejecuta el marcado/JavaScript recibido.
- **Procedimiento de prueba (manual):**
  1. Iniciar sesión (p. ej. `admin` / `Admin.2026`).
  2. Visitar `http://127.0.0.1:5000/buscar?q=<script>alert('XSS')</script>`.
- **Resultado observado (vulnerable):** la respuesta contiene
  `Buscaste: <script>alert('XSS')</script>` **sin escapar**; el navegador ejecuta el
  script (aparece el `alert`).
- **Riesgo e impacto:** ejecución de JavaScript no confiable en el navegador de la
  víctima: robo de cookies/sesión, redirección, registro de teclas, acciones en
  nombre del usuario. Severidad **alta**.

---

## 3. Control de acceso roto (IDOR / BOLA) — `GET /embarque/<id>`

- **Componente/endpoint:** detalle de embarque (`/embarque/<id>`).
- **Descripción:** la aplicación entrega el recurso identificado por `<id>` sin
  verificar que pertenezca al usuario autenticado.
- **Procedimiento de prueba (manual):**
  1. Iniciar sesión como `a.mendoza` / `Trafico.2026` (sus embarques son 101 y 102).
  2. Solicitar directamente `http://127.0.0.1:5000/embarque/103` (pertenece a `l.ramirez`).
- **Resultado observado (vulnerable):** HTTP 200 con los datos completos del
  embarque 103 (cliente, ruta, valor) pese a no ser del usuario.
- **Riesgo e impacto:** acceso no autorizado a información de otros usuarios/clientes
  (datos comerciales sensibles, valor de la carga). Severidad **alta**.

---

## Resultados después de la corrección (app segura, puerto 5001)

| Vulnerabilidad | Antes (5000) | Después (5001) |
|---|---|---|
| SQL Injection | Bypass de login como `admin` | `Acceso denegado` (consulta parametrizada) |
| XSS reflejado | `<script>` ejecutado | `&lt;script&gt;` escapado (no se ejecuta) |
| IDOR/BOLA | Embarque 103 visible (HTTP 200) | **HTTP 403** y evento `ACCESO_DENEGADO_IDOR` en log |

Ver `docs/evidencias-parteA/` para las salidas capturadas y `zap/` para el reporte de OWASP ZAP.
