#!/usr/bin/env python3
"""Genera la presentacion ejecutiva (Entregable 3) - diseno profesional."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ---- Paleta ----
NAVY  = RGBColor(0x0E, 0x24, 0x3C)
NAVY2 = RGBColor(0x14, 0x30, 0x4F)
BLUE  = RGBColor(0x2E, 0x6C, 0xF0)
TEAL  = RGBColor(0x14, 0xB8, 0xA6)
AMBER = RGBColor(0xF2, 0x9A, 0x1F)
RED   = RGBColor(0xE2, 0x4C, 0x3C)
GREEN = RGBColor(0x1F, 0x9D, 0x55)
GRAY  = RGBColor(0x5A, 0x6B, 0x7B)
LGRAY = RGBColor(0x9A, 0xA8, 0xB5)
CARD  = RGBColor(0xEF, 0xF4, 0xF9)
CARD2 = RGBColor(0xE4, 0xED, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK   = RGBColor(0x1B, 0x26, 0x31)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = prs.slide_width, prs.slide_height
FONT = "Segoe UI"
_pg = {"n": 0}

def _rgb(sh, color):
    sh.fill.solid(); sh.fill.fore_color.rgb = color; sh.line.fill.background()
    sh.shadow.inherit = False

def rect(s, x, y, w, h, color, rounded=False, radius=0.08):
    shp = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = s.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    _rgb(sh, color)
    if rounded:
        try: sh.adjustments[0] = radius
        except Exception: pass
    return sh

def oval(s, x, y, d, color):
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    _rgb(sh, color); return sh

def txt(s, x, y, w, h, text, size=16, color=INK, bold=False, align=PP_ALIGN.LEFT,
        anchor=MSO_ANCHOR.TOP, italic=False, spacing=1.0):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = spacing
    r = p.add_run(); r.text = text
    f = r.font; f.size = Pt(size); f.bold = bold; f.italic = italic; f.color.rgb = color; f.name = FONT
    return tb

def bullets(s, x, y, w, h, items, size=15, color=INK, gap=9):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    for i, it in enumerate(items):
        t, c, b = (it if isinstance(it, tuple) else (it, color, False))
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap); p.line_spacing = 1.05
        rd = p.add_run(); rd.text = "●  "; rd.font.size = Pt(9); rd.font.color.rgb = TEAL; rd.font.name = FONT
        r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.color.rgb = c; r.font.bold = b; r.font.name = FONT
    return tb

def chip(s, x, y, w, h, text, fill, tcolor=WHITE, size=11):
    sh = rect(s, x, y, w, h, fill, rounded=True, radius=0.5)
    tf = sh.text_frame; tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text; r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = tcolor; r.font.name = FONT
    return sh

def base(title, kicker=""):
    """Slide de contenido con barra lateral, titulo con acento y pie con numeracion."""
    _pg["n"] += 1
    s = prs.slides.add_slide(BLANK)
    # sidebar
    rect(s, 0, 0, 0.42, 7.5, NAVY)
    rect(s, 0, 0.0, 0.42, 1.5, TEAL)
    # titulo
    if kicker:
        txt(s, 0.95, 0.42, 11, 0.3, kicker.upper(), 11, TEAL, True)
    txt(s, 0.92, 0.72, 11.8, 0.8, title, 25, NAVY, True)
    rect(s, 0.95, 1.46, 1.8, 0.055, TEAL)
    # footer
    rect(s, 0.95, 7.02, 11.45, 0.012, CARD2)
    txt(s, 0.95, 7.08, 8, 0.3, "TransLogística del Bajío · Proyecto final de Ciberseguridad", 9, LGRAY)
    oval(s, 12.5, 7.02, 0.42, NAVY)
    txt(s, 12.5, 7.04, 0.42, 0.38, str(_pg["n"]), 11, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    return s

# ====================== 1. PORTADA ======================
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0, 0, 0.55, 7.5, TEAL)                     # barra lateral teal
rect(s, 9.9, 0, 3.433, 7.5, NAVY2)                 # panel lateral mas claro
oval(s, 11.0, 1.1, 1.9, TEAL)                      # circulo decorativo
oval(s, 11.45, 1.55, 1.0, NAVY2)
rect(s, 10.4, 5.4, 2.6, 0.06, TEAL)
txt(s, 1.15, 0.95, 9, 0.4, "UNIVERSIDAD TECMILENIO  ·  CIBERSEGURIDAD", 13, TEAL, True)
txt(s, 1.1, 2.3, 8.6, 1.9, "Seguridad de aplicaciones web\ny fortalecimiento de la red", 38, WHITE, True, spacing=1.05)
rect(s, 1.17, 4.35, 2.4, 0.07, TEAL)
txt(s, 1.15, 4.65, 8.3, 0.6, "Caso: TransLogística del Bajío, S.A. de C.V.  (organización ficticia)", 16, RGBColor(0xC7,0xD6,0xE4))
txt(s, 1.15, 5.75, 4, 0.35, "INTEGRANTES", 12, TEAL, True)
ib = s.shapes.add_textbox(Inches(1.15), Inches(6.12), Inches(8.3), Inches(1.2)).text_frame
ib.word_wrap = True
for i, (nm, mat) in enumerate([("Roberto Naredo Medellín","AL07149679"),
                               ("Santiago González Ponce","AL03088820"),
                               ("Humberto Tijerina Alanis","AL03003396")]):
    p = ib.paragraphs[0] if i == 0 else ib.add_paragraph()
    p.space_after = Pt(3)
    r = p.add_run(); r.text = nm; r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = FONT
    r2 = p.add_run(); r2.text = "   " + mat; r2.font.size = Pt(11); r2.font.color.rgb = RGBColor(0x9A,0xB4,0xCC); r2.font.name = FONT
txt(s, 10.3, 5.6, 2.9, 1.6, "Presentación\nejecutiva", 18, WHITE, True, PP_ALIGN.LEFT, spacing=1.0)

# ====================== 2. EL PROBLEMA ======================
s = base("El problema: la seguridad no termina en la infraestructura", "Contexto")
bullets(s, 0.95, 1.9, 11.6, 2.6, [
 ("TLB depende de un PORTAL WEB para que sus clientes consulten embarques y datos sensibles.", INK, True),
 "En el avance protegimos la infraestructura: accesos, cifrado, respaldos y diseño de red.",
], 17, gap=12)
box = rect(s, 0.95, 3.5, 11.6, 1.5, RGBColor(0xFD,0xEC,0xE8), rounded=True, radius=0.08)
rect(s, 0.95, 3.5, 0.14, 1.5, RED)
txt(s, 1.35, 3.72, 11, 1.1,
    "Pero una aplicación web vulnerable compromete la información AUNQUE la infraestructura esté protegida.",
    17, RED, True, anchor=MSO_ANCHOR.MIDDLE)
txt(s, 0.95, 5.35, 11.6, 1.3,
    "Objetivo de esta etapa: evaluar y corregir las vulnerabilidades de la aplicación (Parte A) y convertir la segmentación de red —antes solo una propuesta— en un control real y verificado (Parte B).",
    15, GRAY, anchor=MSO_ANCHOR.TOP)

# ====================== 3. QUE HICIMOS ======================
s = base("Qué hicimos", "Alcance")
# Card A
rect(s, 0.95, 1.95, 5.75, 4.6, CARD, rounded=True, radius=0.06)
rect(s, 0.95, 1.95, 5.75, 0.95, BLUE, rounded=True, radius=0.06)
rect(s, 0.95, 2.55, 5.75, 0.35, BLUE)
txt(s, 1.25, 2.12, 5.2, 0.6, "PARTE A — Aplicación web", 17, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
chip(s, 5.75, 2.2, 0.75, 0.42, "60%", WHITE, BLUE, 12)
bullets(s, 1.3, 3.2, 5.1, 3.2, [
 "App de laboratorio en Python / Flask",
 "3 vulnerabilidades: SQL Injection, XSS, IDOR",
 "Explotación, corrección y validación",
 "OWASP ZAP + pruebas manuales",
 "Análisis de registros (logs)",
], 14, gap=11)
# Card B
rect(s, 6.9, 1.95, 5.5, 4.6, CARD, rounded=True, radius=0.06)
rect(s, 6.9, 1.95, 5.5, 0.95, TEAL, rounded=True, radius=0.06)
rect(s, 6.9, 2.55, 5.5, 0.35, TEAL)
txt(s, 7.2, 2.12, 5.0, 0.6, "PARTE B — Red / Firewall", 17, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
chip(s, 11.45, 2.2, 0.75, 0.42, "40%", WHITE, TEAL, 12)
bullets(s, 7.25, 3.2, 4.9, 3.2, [
 "Mejora: firewall y segmentación (pfSense)",
 "DMZ para el portal; INTERNA e IoT separadas",
 "Reglas verificadas con pruebas de conectividad",
 "Respuesta a incidentes (5 etapas)",
], 14, gap=11)

# ====================== 4. HALLAZGOS ======================
s = base("Hallazgos: 3 vulnerabilidades en la aplicación", "Parte A · Identificación")
data = [
 ("1","SQL Injection","Login","Entrar al sistema sin contraseña (acceso como administrador).", RED, "CRÍTICO"),
 ("2","XSS reflejado","Búsqueda","Ejecutar código en el navegador de la víctima; robo de sesión.", AMBER, "ALTO"),
 ("3","IDOR / BOLA","Detalle de embarque","Ver información confidencial de OTROS clientes.", AMBER, "ALTO"),
]
y = 1.95
for num, nombre, ep, impacto, col, sev in data:
    rect(s, 0.95, y, 11.45, 1.45, CARD, rounded=True, radius=0.07)
    rect(s, 0.95, y, 0.16, 1.45, col)
    oval(s, 1.35, y+0.37, 0.72, col)
    txt(s, 1.35, y+0.37, 0.72, 0.72, num, 22, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    txt(s, 2.35, y+0.22, 4.2, 0.5, nombre, 17, NAVY, True)
    txt(s, 2.35, y+0.78, 4.2, 0.4, "Endpoint: " + ep, 12, GRAY)
    txt(s, 6.55, y+0.3, 4.1, 0.9, impacto, 13.5, INK, anchor=MSO_ANCHOR.MIDDLE)
    chip(s, 10.85, y+0.5, 1.4, 0.46, sev, col, WHITE, 12)
    y += 1.62

# ====================== 5. SOLUCIONES ======================
s = base("Soluciones implementadas (no solo propuestas)", "Parte A · Corrección")
rows = [("Vulnerabilidad","Causa","Corrección aplicada"),
        ("SQL Injection","Consulta con texto concatenado","Consultas PARAMETRIZADAS"),
        ("XSS reflejado","Entrada reflejada sin escapar","ESCAPADO de la salida"),
        ("IDOR / BOLA","No verifica al dueño del recurso","Control de ACCESO por objeto (403)")]
gt = s.shapes.add_table(4, 3, Inches(0.95), Inches(2.1), Inches(11.45), Inches(3.1)).table
gt.columns[0].width = Inches(3.1); gt.columns[1].width = Inches(4.5); gt.columns[2].width = Inches(3.85)
for r in range(4):
    gt.rows[r].height = Inches(0.78)
    for c in range(3):
        cell = gt.cell(r, c); cell.text = rows[r][c]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.15)
        run = cell.text_frame.paragraphs[0].runs[0]; run.font.size = Pt(14.5); run.font.name = FONT
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY; run.font.color.rgb = WHITE; run.font.bold = True
        else:
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if r % 2 else CARD
            run.font.color.rgb = INK
            if c == 2: run.font.color.rgb = GREEN; run.font.bold = True
chip(s, 0.95, 5.55, 6.9, 0.5, "Cada corrección está implementada en código, en el repositorio.", RGBColor(0xEA,0xF4,0xEE), GREEN, 13)

# ====================== 6. VALIDACION ======================
s = base("Validación: antes y después", "Parte A · Evidencia")
# antes
rect(s, 0.95, 1.95, 5.75, 4.5, RGBColor(0xFD,0xEC,0xE8), rounded=True, radius=0.06)
rect(s, 0.95, 1.95, 5.75, 0.8, RED, rounded=True, radius=0.06)
rect(s, 0.95, 2.4, 5.75, 0.35, RED)
txt(s, 1.25, 2.02, 5.2, 0.6, "ANTES  ·  app vulnerable", 16, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
bullets(s, 1.3, 3.05, 5.1, 3.2, [
 ("Login burlado: acceso como admin", INK, False),
 "Script XSS ejecutado en el navegador",
 "Embarque ajeno visible",
 ("OWASP ZAP: SQL Injection (Riesgo Alto)", RED, True),
], 14, gap=12)
# despues
rect(s, 6.9, 1.95, 5.5, 4.5, RGBColor(0xE8,0xF5,0xEC), rounded=True, radius=0.06)
rect(s, 6.9, 1.95, 5.5, 0.8, GREEN, rounded=True, radius=0.06)
rect(s, 6.9, 2.4, 5.5, 0.35, GREEN)
txt(s, 7.2, 2.02, 5.0, 0.6, "DESPUÉS  ·  app corregida", 16, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
bullets(s, 7.25, 3.05, 4.9, 3.2, [
 "Acceso denegado al intento de inyección",
 "Script mostrado como texto (no se ejecuta)",
 "Acceso no autorizado → HTTP 403 (y registrado)",
 ("OWASP ZAP: SQL Injection → PASS", GREEN, True),
], 14, gap=12)

# ====================== 7. MEJORA DE RED ======================
s = base("Mejora de red: de la propuesta a la implementación", "Parte B · Firewall")
txt(s, 0.95, 1.85, 11.5, 0.7,
    "En el avance la segmentación era solo un diseño. Ahora está IMPLEMENTADA y PROBADA en un firewall pfSense.",
    16, INK, True)
# zonas
zonas = [("WAN","Internet",GRAY),("LAN","Gestión",BLUE),("DMZ","Portal web",AMBER),
         ("INTERNA","Servidores",TEAL),("IOT","Dispositivos",NAVY2)]
x = 0.95
for z, d, col in zonas:
    rect(s, x, 2.75, 2.15, 1.0, col, rounded=True, radius=0.1)
    txt(s, x, 2.9, 2.15, 0.4, z, 15, WHITE, True, PP_ALIGN.CENTER)
    txt(s, x, 3.3, 2.15, 0.35, d, 10.5, RGBColor(0xE6,0xEE,0xF6), False, PP_ALIGN.CENTER)
    x += 2.34
bullets(s, 0.95, 4.2, 11.5, 2.5, [
 "La DMZ aloja el portal y solo expone sus puertos de servicio.",
 "INTERNA e IOT son inaccesibles desde la LAN y desde la DMZ.",
 ("La DMZ no puede iniciar conexiones a la red interna: un portal comprometido no puede pivotar.", INK, True),
 "Snort (IPS) detecta y bloquea escaneos; todo queda registrado.",
], 14.5, gap=10)

# ====================== 8. RESULTADOS PARTE B ======================
s = base("Resultados de la segmentación (verificados)", "Parte B · Pruebas")
rows = [("Prueba desde la red de gestión","Esperado","Resultado"),
        ("Portal DMZ en puertos publicados (80 / 22)","Permitido","ABIERTO"),
        ("Portal DMZ en puertos no publicados","Bloqueado","BLOQUEADO"),
        ("Acceso a la red INTERNA","Bloqueado","BLOQUEADO"),
        ("Acceso a la red IOT","Bloqueado","BLOQUEADO")]
gt = s.shapes.add_table(5, 3, Inches(0.95), Inches(2.05), Inches(11.45), Inches(3.5)).table
gt.columns[0].width = Inches(6.2); gt.columns[1].width = Inches(2.75); gt.columns[2].width = Inches(2.5)
for r in range(5):
    gt.rows[r].height = Inches(0.68)
    for c in range(3):
        cell = gt.cell(r, c); cell.text = rows[r][c]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE; cell.margin_left = Inches(0.15)
        run = cell.text_frame.paragraphs[0].runs[0]; run.font.size = Pt(13.5); run.font.name = FONT
        if c >= 1: cell.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY; run.font.color.rgb = WHITE; run.font.bold = True
        else:
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if r % 2 else CARD
            run.font.color.rgb = INK
            if c == 2:
                run.font.bold = True
                run.font.color.rgb = GREEN if rows[r][2] == "ABIERTO" else RED
chip(s, 0.95, 5.95, 7.6, 0.5, "La superficie de ataque se reduce y se contiene el movimiento lateral.", CARD, NAVY, 13)

# ====================== 9. RESPUESTA A INCIDENTES ======================
s = base("Respuesta a incidentes", "Procedimiento")
etapas = [("Detección","Logs de app y firewall; OWASP ZAP"),
          ("Análisis","Reconstruir el vector desde los registros"),
          ("Contención","Versión corregida + segmentación de red"),
          ("Recuperación","Restauración desde respaldo verificado"),
          ("Verificación","Repetir pruebas y ZAP; revisar registros")]
x = 0.95
cols = [BLUE, TEAL, AMBER, GREEN, NAVY2]
for i, (nombre, desc) in enumerate(etapas):
    rect(s, x, 2.2, 2.2, 3.0, CARD, rounded=True, radius=0.08)
    rect(s, x, 2.2, 2.2, 0.68, cols[i], rounded=True, radius=0.08)
    rect(s, x, 2.6, 2.2, 0.28, cols[i])
    oval(s, x+0.85, 1.85, 0.6, cols[i])
    txt(s, x+0.85, 1.85, 0.6, 0.6, str(i+1), 18, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    txt(s, x, 2.33, 2.2, 0.5, nombre, 13, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    txt(s, x+0.18, 3.05, 1.85, 2.0, desc, 12, INK)
    x += 2.33
txt(s, 0.95, 5.55, 11.5, 0.8,
    "Se distinguen las acciones probadas en laboratorio de las recomendaciones pendientes.", 14, GRAY)

# ====================== 10. CONCLUSIONES ======================
s = base("Conclusiones y próximos pasos", "Cierre")
for i, (t, _) in enumerate([("Las 3 vulnerabilidades obligatorias fueron corregidas y validadas (antes/después con OWASP ZAP).",0),
                            ("La segmentación de red quedó implementada y verificada, no solo propuesta.",0),
                            ("Los registros sostienen la detección y el análisis de incidentes.",0)]):
    y = 1.95 + i*0.95
    rect(s, 0.95, y, 11.45, 0.8, RGBColor(0xE8,0xF5,0xEC), rounded=True, radius=0.12)
    oval(s, 1.2, y+0.2, 0.4, GREEN)
    txt(s, 1.2, y+0.17, 0.4, 0.4, "✓", 14, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    txt(s, 1.85, y, 10.3, 0.8, t, 14.5, INK, False, anchor=MSO_ANCHOR.MIDDLE)
txt(s, 0.95, 5.0, 11, 0.4, "Próximos pasos (recomendaciones)", 14, NAVY, True)
bullets(s, 0.95, 5.5, 11.45, 1.3, [
 "Hash de contraseñas y cabeceras de seguridad (CSP, anti-CSRF) en la aplicación.",
 "MFA, SIEM centralizado y endurecimiento de pfSense (contraseña, NTP, reglas WAN).",
], 13.5, gap=7)

# ====================== 11. CIERRE ======================
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0, 0, 0.55, 7.5, TEAL)
oval(s, 10.6, 4.6, 2.6, NAVY2)
oval(s, 11.2, 5.2, 1.4, TEAL)
txt(s, 1.2, 2.5, 10, 1.0, "Gracias", 46, WHITE, True)
rect(s, 1.27, 3.75, 2.4, 0.07, TEAL)
txt(s, 1.2, 4.05, 10.5, 0.6, "Seguridad de aplicaciones web y fortalecimiento de la red  ·  TransLogística del Bajío", 15, RGBColor(0xC7,0xD6,0xE4))
txt(s, 1.2, 5.3, 10, 0.35, "REPOSITORIO", 11, TEAL, True)
txt(s, 1.2, 5.65, 11, 0.4, "github.com/FrikiNews/proyecto-final-ciberseguridad-tlb", 14, WHITE, True)
txt(s, 1.2, 6.5, 11, 0.4, "Roberto Naredo Medellín   ·   Santiago González Ponce   ·   Humberto Tijerina Alanis",
    12, RGBColor(0x9A,0xB4,0xCC))

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "Presentacion-Ejecutiva-TLB.pptx")
prs.save(out)
print("OK:", out, "-", len(prs.slides._sldIdLst), "diapositivas")
