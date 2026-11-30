#!/usr/bin/env python3
"""
Portal de Rastreo TLB - VERSION CORREGIDA (segura)
Corrige las tres vulnerabilidades de app_vulnerable.py:
  1. SQL Injection -> consulta PARAMETRIZADA (placeholders ?)
  2. XSS reflejado -> se ESCAPA la entrada del usuario (markupsafe.escape)
  3. IDOR / BOLA    -> se VERIFICA que el recurso pertenezca al usuario (o rol admin)

Ademas registra los intentos de acceso no autorizado para su deteccion (Actividad 5).
Ejecuta en el puerto 5001.
"""
from flask import Flask, request, session, redirect, url_for, abort
from markupsafe import escape
import sqlite3, logging, os

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "portal.db")
app = Flask(__name__)
app.secret_key = os.environ.get("TLB_SECRET", "cambia-esta-clave-en-produccion")

os.makedirs(os.path.join(BASE, "logs"), exist_ok=True)
logging.basicConfig(
    filename=os.path.join(BASE, "logs", "app_seguro.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("tlb-seguro")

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
<title>Portal de Rastreo TLB (seguro)</title>
<style>body{{font-family:Arial;margin:2rem;background:#eef4ee}}
.box{{background:#fff;border:1px solid #ccc;border-radius:8px;padding:1.2rem;max-width:720px}}
h2{{color:#1e7a46}} input{{padding:.4rem;margin:.2rem 0;width:260px}}
a{{color:#1e7a46}} table{{border-collapse:collapse}} td,th{{border:1px solid #bbb;padding:.3rem .6rem}}</style>
</head><body><div class=box>{cuerpo}</div></body></html>"""

@app.route("/")
def inicio():
    if "usuario" in session:
        return redirect(url_for("panel"))
    cuerpo = """<h2>Portal de Rastreo TLB (seguro)</h2>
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
    # *** CORREGIDO: consulta PARAMETRIZADA (el motor separa codigo de datos) ***
    fila = con.execute(
        "SELECT id, usuario, rol FROM usuarios WHERE usuario = ? AND password = ?",
        (usuario, password),
    ).fetchone()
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
                  (f["id"], f["id"], escape(f["cliente"]), escape(f["origen"]),
                   escape(f["destino"]), f["valor_mxn"], escape(f["estado"])))
    cuerpo = ("<h2>Bienvenido, %s (%s)</h2>"
              "<form action=/buscar><input name=q placeholder='buscar cliente'><button>Buscar</button></form>"
              "<p>Tus embarques:</p><table>%s</table>"
              "<p><a href=/logout>salir</a></p>" %
              (escape(session["usuario"]), escape(session["rol"]), tabla))
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/buscar")
def buscar():
    if "usuario" not in session:
        return redirect(url_for("inicio"))
    q = request.args.get("q", "")
    # *** CORREGIDO: se ESCAPA la entrada antes de reflejarla ***
    cuerpo = "<h2>Resultados de busqueda</h2><p>Buscaste: " + str(escape(q)) + "</p><a href=/panel>volver</a>"
    return PAGINA.format(cuerpo=cuerpo)

@app.route("/embarque/<int:id>")
def embarque(id):
    if "usuario" not in session:
        return redirect(url_for("inicio"))
    con = db()
    f = con.execute("SELECT * FROM embarques WHERE id = ?", (id,)).fetchone()
    con.close()
    if not f:
        return PAGINA.format(cuerpo="<h2>No encontrado</h2><a href=/panel>volver</a>")
    # *** CORREGIDO: control de acceso a nivel de objeto (IDOR/BOLA) ***
    if f["propietario_id"] != session["uid"] and session["rol"] != "admin":
        log.warning("ACCESO_DENEGADO_IDOR ip=%s usuario=%s intento_embarque=%s propietario=%s",
                    request.remote_addr, session["usuario"], id, f["propietario_id"])
        abort(403)
    cuerpo = ("<h2>Embarque %s</h2><table>"
              "<tr><th>Cliente</th><td>%s</td></tr>"
              "<tr><th>Origen</th><td>%s</td></tr><tr><th>Destino</th><td>%s</td></tr>"
              "<tr><th>Valor</th><td>$%s</td></tr><tr><th>Estado</th><td>%s</td></tr></table>"
              "<a href=/panel>volver</a>" %
              (f["id"], escape(f["cliente"]), escape(f["origen"]), escape(f["destino"]),
               f["valor_mxn"], escape(f["estado"])))
    return PAGINA.format(cuerpo=cuerpo)

@app.errorhandler(403)
def prohibido(e):
    return PAGINA.format(cuerpo="<h2>403 - No autorizado</h2>"
                         "<p>No tienes permiso para ver este recurso.</p><a href=/panel>volver</a>"), 403

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)
