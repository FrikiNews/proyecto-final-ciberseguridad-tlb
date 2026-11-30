# Proyecto final de Ciberseguridad — Portal de Rastreo TLB (laboratorio Flask)

Aplicación web de laboratorio desarrollada para el **Proyecto final** del caso
**TransLogística del Bajío, S.A. de C.V.** (organización ficticia). Contiene, de
forma **intencional y controlada**, tres vulnerabilidades del Top 10 de OWASP y su
versión corregida, para demostrar su identificación, explotación y mitigación.

> ⚠️ **Solo para laboratorio.** Datos ficticios. No desplegar en producción ni en
> redes no autorizadas. Las pruebas se realizan únicamente sobre esta aplicación.

## Vulnerabilidades incluidas (Parte A)

| # | Vulnerabilidad | Endpoint | Causa | Corrección |
|---|----------------|----------|-------|------------|
| 1 | SQL Injection | `POST /login` | Consulta SQL construida por concatenación | Consulta **parametrizada** (`?`) |
| 2 | XSS reflejado | `GET /buscar?q=` | Entrada reflejada sin escapar | **Escapado** de salida (`markupsafe.escape`) |
| 3 | IDOR / BOLA | `GET /embarque/<id>` | No verifica el propietario del recurso | **Control de acceso** por objeto (owner/rol) |

- `app_vulnerable.py` → versión **vulnerable** (puerto 5000)
- `app_seguro.py` → versión **corregida** (puerto 5001)

## Requisitos
- Python 3.10+
- `pip install -r requirements.txt`

## Ejecución

```bash
# 1) Crear la base de datos con datos ficticios
python3 db_seed.py

# 2a) Versión vulnerable (puerto 5000)
python3 app_vulnerable.py

# 2b) Versión corregida (en otra terminal, puerto 5001)
python3 app_seguro.py
```

Abre `http://127.0.0.1:5000` (vulnerable) o `http://127.0.0.1:5001` (segura).

### Cuentas de prueba (ficticias)

| Usuario | Contraseña | Rol |
|---------|-----------|-----|
| admin | Admin.2026 | admin |
| a.mendoza | Trafico.2026 | operador |
| l.ramirez | Factura.2026 | facturacion |

## Pruebas reproducibles

Con ambas apps corriendo:

```bash
bash demos/pruebas.sh
```

Reproduce las 3 vulnerabilidades (vulnerable vs corregida) con `curl`.
Ver `demos/README-pruebas.md` para los pasos manuales y los payloads.

## Registros (Actividad 5)
Cada app escribe en `logs/app_vulnerable.log` y `logs/app_seguro.log`:
accesos (IP, método, ruta, estado, usuario), `LOGIN_FALLIDO` y, en la versión
segura, `ACCESO_DENEGADO_IDOR` cuando se bloquea un acceso no autorizado.

## OWASP ZAP (Actividad 1 y 4)
En `zap/` se incluye el reporte del análisis de OWASP ZAP sobre la app vulnerable
y las instrucciones para reproducirlo.

## Estructura
```
proyecto-final/
├── app_vulnerable.py     # app con las 3 vulnerabilidades
├── app_seguro.py         # app corregida
├── db_seed.py            # crea portal.db con datos ficticios
├── schema.sql            # esquema de la base de datos
├── requirements.txt
├── demos/                # pruebas reproducibles (curl) y pasos manuales
├── zap/                  # reportes de OWASP ZAP
├── logs/                 # registros generados
└── docs/                 # material de apoyo del informe
```

## Nota sobre contraseñas
En el laboratorio las contraseñas se guardan en texto plano para que la demostración
de SQL Injection sea clara. En producción deben almacenarse con **hash** (p. ej.
`werkzeug.security.generate_password_hash`), como se indica en el informe.
