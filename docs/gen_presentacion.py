#!/usr/bin/env python3
"""Genera la presentacion ejecutiva (Entregable 3) en PowerPoint."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

AZUL   = RGBColor(0x1A, 0x3C, 0x5A)
AZUL2  = RGBColor(0x2C, 0x5F, 0x8A)
ROJO   = RGBColor(0xC0, 0x39, 0x2B)
VERDE  = RGBColor(0x1E, 0x7A, 0x46)
GRIS   = RGBColor(0x5D, 0x6D, 0x7E)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
NEGRO  = RGBColor(0x1B, 0x26, 0x31)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
W = prs.slide_width

def slide():
    return prs.slides.add_slide(BLANK)

def rect(s, x, y, w, h, color):
    from pptx.enum.shapes import MSO_SHAPE
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    sh.fill.solid(); sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    return sh

def tb(s, x, y, w, h, text, size=18, color=NEGRO, bold=False, align=PP_ALIGN.LEFT):
    box = s.shapes.add_textbox(x, y, w, h); tf = box.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    r.font.name = "Segoe UI"
    return box

def bullets(s, x, y, w, h, items, size=16):
    box = s.shapes.add_textbox(x, y, w, h); tf = box.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        lvl = 0; txt = it; col = NEGRO; bold = False
        if isinstance(it, tuple):
            txt, col, bold = it
        p.space_after = Pt(8)
        r = p.add_run(); r.text = "•  " + txt
        r.font.size = Pt(size); r.font.color.rgb = col; r.font.bold = bold; r.font.name = "Segoe UI"
    return box

def header(s, titulo, kicker="PROYECTO FINAL DE CIBERSEGURIDAD"):
    rect(s, 0, 0, W, Inches(1.15), AZUL)
    tb(s, Inches(0.5), Inches(0.12), Inches(12), Inches(0.3), kicker, 11, RGBColor(0x9D,0xC2,0xE0), True)
    tb(s, Inches(0.5), Inches(0.42), Inches(12.3), Inches(0.7), titulo, 24, BLANCO, True)

# ---------- 1. Portada ----------
s = slide()
rect(s, 0, 0, W, prs.slide_height, AZUL)
rect(s, 0, Inches(2.6), Inches(0.25), Inches(2.3), ROJO)
tb(s, Inches(0.7), Inches(1.0), Inches(12), Inches(0.4), "UNIVERSIDAD TECMILENIO  ·  CIBERSEGURIDAD", 13, RGBColor(0x9D,0xC2,0xE0), True)
tb(s, Inches(0.7), Inches(2.6), Inches(12), Inches(1.6),
   "Seguridad de aplicaciones web y\nfortalecimiento de la red", 40, BLANCO, True)
tb(s, Inches(0.7), Inches(4.5), Inches(12), Inches(0.6),
   "TransLogística del Bajío, S.A. de C.V. (caso ficticio)", 20, RGBColor(0xD6,0xE4,0xF0))
tb(s, Inches(0.7), Inches(5.55), Inches(12), Inches(0.4), "Presentación ejecutiva", 14, RGBColor(0x9D,0xC2,0xE0), True)
_ib = s.shapes.add_textbox(Inches(0.7), Inches(6.0), Inches(12), Inches(1.3)).text_frame
_ib.word_wrap = True
for i,(nm,mat) in enumerate([("Roberto Naredo Medellín","AL07149679"),
                             ("Santiago González Ponce","AL03088820"),
                             ("Humberto Tijerina Alanis","AL03003396")]):
    p = _ib.paragraphs[0] if i==0 else _ib.add_paragraph()
    r = p.add_run(); r.text = nm + "    " + mat
    r.font.size = Pt(13); r.font.color.rgb = RGBColor(0xD6,0xE4,0xF0); r.font.name = "Segoe UI"

# ---------- 2. Contexto y problema ----------
s = slide(); header(s, "El problema: la seguridad no termina en la infraestructura")
bullets(s, Inches(0.6), Inches(1.6), Inches(12), Inches(5),[
 ("TLB depende de un PORTAL WEB para que sus clientes consulten embarques y datos.", NEGRO, True),
 "En el avance protegimos la infraestructura: accesos, cifrado, respaldos y diseño de red.",
 ("Pero una aplicación web vulnerable compromete la información AUNQUE la infraestructura esté protegida.", ROJO, True),
 "Objetivo de esta etapa: evaluar y corregir las vulnerabilidades de la aplicación, y convertir la segmentación de red (antes en papel) en un control real y verificado.",
], 18)

# ---------- 3. Alcance ----------
s = slide(); header(s, "Qué hicimos")
rect(s, Inches(0.6), Inches(1.7), Inches(5.9), Inches(4.4), RGBColor(0xED,0xF3,0xF9))
tb(s, Inches(0.85), Inches(1.9), Inches(5.4), Inches(0.5), "PARTE A — Aplicación web (60%)", 18, AZUL2, True)
bullets(s, Inches(0.85), Inches(2.5), Inches(5.4), Inches(3.5), [
 "App de laboratorio en Python/Flask",
 "3 vulnerabilidades: SQL Injection, XSS, IDOR",
 "Explotación, corrección y validación",
 "OWASP ZAP + pruebas manuales",
 "Análisis de registros",
], 15)
rect(s, Inches(6.8), Inches(1.7), Inches(5.9), Inches(4.4), RGBColor(0xEA,0xF4,0xEE))
tb(s, Inches(7.05), Inches(1.9), Inches(5.4), Inches(0.5), "PARTE B — Red (40%)", 18, VERDE, True)
bullets(s, Inches(7.05), Inches(2.5), Inches(5.4), Inches(3.5), [
 "Mejora: firewall y segmentación (pfSense)",
 "DMZ para el portal; red interna e IoT separadas",
 "Reglas verificadas con pruebas de conectividad",
 "Respuesta a incidentes (5 etapas)",
], 15)

# ---------- 4. Hallazgos Parte A ----------
s = slide(); header(s, "Hallazgos: 3 vulnerabilidades críticas en la aplicación")
data = [
 ("SQL Injection", "Login", "Entrar al sistema sin contraseña (bypass como administrador).", ROJO, "CRÍTICO"),
 ("XSS reflejado", "Búsqueda", "Ejecutar código en el navegador de la víctima; robo de sesión.", RGBColor(0xE0,0x7B,0x39), "ALTO"),
 ("IDOR / BOLA", "Detalle de embarque", "Ver información confidencial de OTROS clientes.", RGBColor(0xE0,0x7B,0x39), "ALTO"),
]
y = Inches(1.7)
for nombre, ep, impacto, col, sev in data:
    rect(s, Inches(0.6), y, Inches(12.1), Inches(1.5), RGBColor(0xF4,0xF6,0xF8))
    rect(s, Inches(0.6), y, Inches(0.18), Inches(1.5), col)
    tb(s, Inches(0.95), y+Inches(0.12), Inches(4), Inches(0.5), nombre, 17, AZUL, True)
    tb(s, Inches(0.95), y+Inches(0.65), Inches(4), Inches(0.5), "Endpoint: " + ep, 12, GRIS)
    tb(s, Inches(5.2), y+Inches(0.3), Inches(5.8), Inches(0.9), impacto, 14, NEGRO)
    tb(s, Inches(11.1), y+Inches(0.45), Inches(1.5), Inches(0.5), sev, 15, col, True, PP_ALIGN.CENTER)
    y = y + Inches(1.72)

# ---------- 5. Soluciones ----------
s = slide(); header(s, "Soluciones implementadas (no solo propuestas)")
rows = [
 ("Vulnerabilidad", "Causa", "Corrección aplicada"),
 ("SQL Injection", "Consulta con texto concatenado", "Consultas PARAMETRIZADAS"),
 ("XSS reflejado", "Entrada reflejada sin escapar", "ESCAPADO de la salida"),
 ("IDOR / BOLA", "No verifica al dueño del recurso", "Control de ACCESO por objeto (403)"),
]
tbl = s.shapes.add_table(4, 3, Inches(0.6), Inches(1.8), Inches(12.1), Inches(3.2)).table
tbl.columns[0].width = Inches(3.2); tbl.columns[1].width = Inches(4.4); tbl.columns[2].width = Inches(4.5)
for r in range(4):
    for c in range(3):
        cell = tbl.cell(r, c); cell.text = rows[r][c]
        par = cell.text_frame.paragraphs[0]; par.runs[0].font.size = Pt(15); par.runs[0].font.name = "Segoe UI"
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = AZUL; par.runs[0].font.color.rgb = BLANCO; par.runs[0].font.bold = True
        else:
            par.runs[0].font.color.rgb = NEGRO
            if c == 2: par.runs[0].font.color.rgb = VERDE; par.runs[0].font.bold = True
tb(s, Inches(0.6), Inches(5.4), Inches(12), Inches(0.8),
   "Cada corrección se implementó en código y quedó en el repositorio de GitHub.", 15, GRIS, True)

# ---------- 6. Validacion ----------
s = slide(); header(s, "Validación: antes y después")
rect(s, Inches(0.6), Inches(1.7), Inches(5.9), Inches(4.5), RGBColor(0xFD,0xF3,0xF2))
tb(s, Inches(0.85), Inches(1.9), Inches(5.4), Inches(0.5), "ANTES (app vulnerable)", 18, ROJO, True)
bullets(s, Inches(0.85), Inches(2.5), Inches(5.4), Inches(3.6), [
 "Login burlado: acceso como admin",
 "Script XSS ejecutado en el navegador",
 "Embarque ajeno visible",
 "OWASP ZAP: SQL Injection (Riesgo Alto)",
], 16)
rect(s, Inches(6.8), Inches(1.7), Inches(5.9), Inches(4.5), RGBColor(0xEA,0xF4,0xEE))
tb(s, Inches(7.05), Inches(1.9), Inches(5.4), Inches(0.5), "DESPUÉS (app corregida)", 18, VERDE, True)
bullets(s, Inches(7.05), Inches(2.5), Inches(5.4), Inches(3.6), [
 "Acceso denegado al intento de inyección",
 "Script mostrado como texto (no se ejecuta)",
 "Acceso no autorizado → HTTP 403 (y registrado)",
 "OWASP ZAP: SQL Injection → PASS",
], 16)

# ---------- 7. Parte B ----------
s = slide(); header(s, "Mejora de red: de la propuesta a la implementación")
bullets(s, Inches(0.6), Inches(1.6), Inches(12), Inches(2.2), [
 ("En el avance la segmentación era solo un diseño. Ahora está IMPLEMENTADA y PROBADA en un firewall pfSense.", NEGRO, True),
], 18)
rect(s, Inches(0.6), Inches(3.0), Inches(12.1), Inches(3.2), RGBColor(0xED,0xF3,0xF9))
tb(s, Inches(0.85), Inches(3.2), Inches(12), Inches(0.5), "Cuatro zonas separadas con denegación por omisión:", 16, AZUL2, True)
bullets(s, Inches(0.85), Inches(3.8), Inches(11.8), Inches(2.3), [
 "DMZ: aloja el portal web, solo expone sus puertos de servicio.",
 "INTERNA e IOT: inaccesibles desde la LAN y desde la DMZ.",
 "La DMZ no puede iniciar conexiones a la red interna (si el portal es comprometido, no hay pivote).",
 "Snort (IPS) detecta y bloquea escaneos; todo queda registrado.",
], 15)

# ---------- 8. Resultados Parte B ----------
s = slide(); header(s, "Resultados de la segmentación (verificados)")
rows = [
 ("Prueba desde la red de gestión", "Resultado esperado", "Obtenido"),
 ("Portal DMZ en puertos publicados (80/22)", "Permitido", "ABIERTO"),
 ("Portal DMZ en puertos no publicados", "Bloqueado", "BLOQUEADO"),
 ("Acceso a la red INTERNA", "Bloqueado", "BLOQUEADO"),
 ("Acceso a la red IOT", "Bloqueado", "BLOQUEADO"),
]
tbl = s.shapes.add_table(5, 3, Inches(0.6), Inches(1.8), Inches(12.1), Inches(3.6)).table
tbl.columns[0].width = Inches(6.1); tbl.columns[1].width = Inches(3.3); tbl.columns[2].width = Inches(2.7)
for r in range(5):
    for c in range(3):
        cell = tbl.cell(r, c); cell.text = rows[r][c]
        par = cell.text_frame.paragraphs[0]; run = par.runs[0]; run.font.size = Pt(14); run.font.name = "Segoe UI"
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = AZUL; run.font.color.rgb = BLANCO; run.font.bold = True
        else:
            run.font.color.rgb = NEGRO
            if c == 2:
                run.font.bold = True
                run.font.color.rgb = VERDE if rows[r][2] == "ABIERTO" else ROJO
tb(s, Inches(0.6), Inches(5.7), Inches(12), Inches(0.6),
   "La superficie de ataque se reduce y se contiene el movimiento lateral.", 15, GRIS, True)

# ---------- 9. Respuesta a incidentes ----------
s = slide(); header(s, "Respuesta a incidentes")
etapas = [("Detección","Logs de app y firewall; OWASP ZAP"),
          ("Análisis","Reconstruir el vector desde los registros"),
          ("Contención","Versión corregida + segmentación de red"),
          ("Recuperación","Restauración desde respaldo verificado"),
          ("Verificación","Repetir pruebas y ZAP; revisar registros")]
x = Inches(0.6)
for nombre, desc in etapas:
    rect(s, x, Inches(2.0), Inches(2.35), Inches(2.9), RGBColor(0xED,0xF3,0xF9))
    rect(s, x, Inches(2.0), Inches(2.35), Inches(0.6), AZUL2)
    tb(s, x, Inches(2.08), Inches(2.35), Inches(0.5), nombre, 13, BLANCO, True, PP_ALIGN.CENTER)
    tb(s, x+Inches(0.12), Inches(2.8), Inches(2.1), Inches(2.0), desc, 12, NEGRO)
    x = x + Inches(2.45)
tb(s, Inches(0.6), Inches(5.3), Inches(12), Inches(0.8),
   "Se distinguen las acciones probadas en laboratorio de las recomendaciones pendientes.", 14, GRIS, True)

# ---------- 10. Conclusiones ----------
s = slide(); header(s, "Conclusiones y próximos pasos")
bullets(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(3.2), [
 ("Las 3 vulnerabilidades obligatorias fueron corregidas y validadas (antes/después con OWASP ZAP).", VERDE, True),
 ("La segmentación de red quedó implementada y verificada, no solo propuesta.", VERDE, True),
 "Los registros sostienen la detección y el análisis de incidentes.",
], 17)
tb(s, Inches(0.6), Inches(4.7), Inches(12), Inches(0.5), "Recomendaciones (próximos pasos):", 16, AZUL2, True)
bullets(s, Inches(0.6), Inches(5.2), Inches(12.1), Inches(1.6), [
 "Hash de contraseñas y cabeceras de seguridad (CSP, anti-CSRF) en la aplicación.",
 "MFA, SIEM centralizado y endurecimiento de pfSense (contraseña, NTP, reglas WAN).",
], 15)
tb(s, Inches(0.6), Inches(6.85), Inches(12), Inches(0.4),
   "Repositorio: github.com/FrikiNews/proyecto-final-ciberseguridad-tlb", 12, GRIS, True)

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "Presentacion-Ejecutiva-TLB.pptx")
prs.save(out)
print("Presentacion creada:", out, "(", len(prs.slides._sldIdLst), "diapositivas )")
