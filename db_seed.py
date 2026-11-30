#!/usr/bin/env python3
"""Crea e inicializa la base de datos portal.db con datos ficticios de laboratorio."""
import sqlite3, os

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "portal.db")

usuarios = [
    # id, usuario, password, rol
    (1, "admin",     "Admin.2026",   "admin"),
    (2, "a.mendoza", "Trafico.2026", "operador"),
    (3, "l.ramirez", "Factura.2026", "facturacion"),
]

embarques = [
    # id, propietario_id, cliente, origen, destino, valor_mxn, estado
    (101, 2, "AutoPartes del Centro", "Queretaro", "Leon",            185000, "En ruta"),
    (102, 2, "Comercial Bajio",       "Queretaro", "San Luis Potosi", 92000,  "Entregado"),
    (103, 3, "Refacciones Guzman",    "Leon",      "Aguascalientes",  410000, "En ruta"),
    (104, 3, "Distribuidora Norte",   "Queretaro", "Monterrey",       760000, "Programado"),
    (105, 1, "Cliente Confidencial",  "Queretaro", "CDMX",            1250000,"En ruta"),
]

def main():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    with open(os.path.join(BASE, "schema.sql"), encoding="utf-8") as f:
        con.executescript(f.read())
    con.executemany("INSERT INTO usuarios VALUES (?,?,?,?)", usuarios)
    con.executemany("INSERT INTO embarques VALUES (?,?,?,?,?,?,?)", embarques)
    con.commit()
    con.close()
    print("Base de datos creada en", DB)
    print("Usuarios:", [u[1] for u in usuarios])

if __name__ == "__main__":
    main()
