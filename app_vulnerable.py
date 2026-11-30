#!/usr/bin/env python3
"""
Portal de Rastreo TLB - VERSION VULNERABLE (solo laboratorio)
Contiene DE FORMA INTENCIONAL tres vulnerabilidades:
  1. SQL Injection  -> en el login (consulta construida por concatenacion)
  2. XSS reflejado  -> en /buscar (se refleja la entrada sin escapar)
  3. IDOR / BOLA     -> en /embarque/<id> (no verifica el propietario del recurso)

NO USAR FUERA DEL LABORATORIO. Datos ficticios.
Ejecuta en el puerto 5000.
"""
from flask import Flask, request, session, redirect, url_for, Response
import sqlite3, logging, os

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "portal.db")
app = Flask(__name__)
app.secret_key = "clave-laboratorio-insegura"  # solo laboratorio

# ---- Registro de eventos (Actividad 5) ----
os.makedirs(os.path.join(BASE, "logs"), exist_ok=True)
logging.basicConfig(
    filename=os.path.join(BASE, "logs", "app_vulnerable.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("tlb")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

@app.after_request
def registrar(resp):
    log.info("ACCESO ip=%s metodo=%s ruta=%s estado=%s usuario=%s",
             request.remote_addr, request.method, request.full_path,
             resp.status_code, session.get("usuario", "-"))
    return resp

PAGINA = """<!doctype html><html lang=es><head><meta charset=utf-8>
<title>Portal de Rastreo TLB</title>
<style>body{{font-family:Arial;margin:2rem;background:#f4f6f8}}
.box{{background:#fff;border:1px solid #ccc;border-radius:8px;padding:1.2rem;max-width:720px}}
h2{{color:#1a3c5a}} input{{padding:.4rem;margin:.2rem 0;width:260px}}
a{{color:#2c5f8a}} table{{border-collapse:collapse}} td,th{{border:1px solid #bbb;padding:.3rem .6rem}}</style>
</head><body><div class=box>{cuerpo}</div></body></html>"""

@app.route("/")
def inicio():
    if "usuario" in session:
        return redirect(url_for("panel"))
    cuerpo = """<h2>Portal de Rastreo TLB</h2>
    <form method=post action=/login>
      <div><input name=usuario placeholder=usuario></div>
      <div><input name=password type=password placeholder=password></div>
      <button>Entrar</button>
    </form>"""
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "")
    password = request.form.get("password", "")
    con = db()
    # *** VULNERABLE: SQL Injection por concatenacion de cadenas ***
    query = ("SELECT id, usuario, rol FROM usuarios "
             "WHERE usuario = '%s' AND password = '%s'" % (usuario, password))
    log.info("LOGIN_QUERY %s", query)
    try:
        fila = con.execute(query).fetchone()
    except Exception as e:
        log.warning("LOGIN_ERROR %s", e)
        fila = None
    con.close()
    if fila:
        session["uid"] = fila["id"]
        session["usuario"] = fila["usuario"]
        session["rol"] = fila["rol"]
        return redirect(url_for("panel"))
    log.warning("LOGIN_FALLIDO ip=%s usuario=%s", request.remote_addr, usuario)
    return PAGINA.format(cuerpo="<h2>Acceso denegado</h2><a href=/>volver</a>")

@app.route("/panel")
def panel():
    if "usuario" not in session:
        return redirect(url_for("inicio"))
    con = db()
    filas = con.execute("SELECT * FROM embarques WHERE propietario_id = ?",
                        (session["uid"],)).fetchall()
    con.close()
    tabla = "<tr><th>ID</th><th>Cliente</th><th>Origen</th><th>Destino</th><th>Valor</th><th>Estado</th></tr>"
    for f in filas:
        tabla += ("<tr><td><a href=/embarque/%s>%s</a></td><td>%s</td><td>%s</td>"
                  "<td>%s</td><td>$%s</td><td>%s</td></tr>" %
                  (f["id"], f["id"], f["cliente"], f["origen"], f["destino"], f["valor_mxn"], f["estado"]))
    cuerpo = ("<h2>Bienvenido, %s (%s)</h2>"
              "<form action=/buscar><input name=q placeholder='buscar cliente'><button>Buscar</button></form>"
              "<p>Tus embarques:</p><table>%s</table>"
              "<p><a href=/logout>salir</a></p>" % (session["usuario"], session["rol"], tabla))
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/buscar")
def buscar():
    if "usuario" not in session:
        return redirect(url_for("inicio"))
    q = request.args.get("q", "")
    # *** VULNERABLE: XSS reflejado, se inserta 'q' sin escapar ***
    cuerpo = "<h2>Resultados de busqueda</h2><p>Buscaste: " + q + "</p><a href=/panel>volver</a>"
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/embarque/<int:id>")
def embarque(id):
    if "usuario" not in session:
        return redirect(url_for("inicio"))
    con = db()
    # *** VULNERABLE: IDOR/BOLA, no se verifica que el embarque pertenezca al usuario ***
    f = con.execute("SELECT * FROM embarques WHERE id = ?", (id,)).fetchone()
    con.close()
    if not f:
        return PAGINA.format(cuerpo="<h2>No encontrado</h2><a href=/panel>volver</a>")
    cuerpo = ("<h2>Embarque %s</h2><table>"
              "<tr><th>Cliente</th><td>%s</td></tr>"
              "<tr><th>Origen</th><td>%s</td></tr><tr><th>Destino</th><td>%s</td></tr>"
              "<tr><th>Valor</th><td>$%s</td></tr><tr><th>Estado</th><td>%s</td></tr>"
              "<tr><th>Propietario (uid)</th><td>%s</td></tr></table><a href=/panel>volver</a>" %
              (f["id"], f["cliente"], f["origen"], f["destino"], f["valor_mxn"], f["estado"], f["propietario_id"]))
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
