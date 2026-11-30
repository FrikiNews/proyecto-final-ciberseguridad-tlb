-- Esquema de la base de datos del laboratorio (Portal de Rastreo TLB)
-- Datos FICTICIOS, solo para el laboratorio.
DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS embarques;

CREATE TABLE usuarios (
    id       INTEGER PRIMARY KEY,
    usuario  TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,   -- texto plano SOLO para el laboratorio (ver README)
    rol      TEXT NOT NULL    -- admin | operador | facturacion
);

CREATE TABLE embarques (
    id            INTEGER PRIMARY KEY,
    propietario_id INTEGER NOT NULL,   -- a que usuario pertenece el embarque
    cliente       TEXT NOT NULL,
    origen        TEXT NOT NULL,
    destino       TEXT NOT NULL,
    valor_mxn     INTEGER NOT NULL,
    estado        TEXT NOT NULL,
    FOREIGN KEY (propietario_id) REFERENCES usuarios(id)
);
