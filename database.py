import sqlite3

def conectar():
    conn = sqlite3.connect("tareas.db")
    conn.row_factory = sqlite3.Row  # permite leer columnas por nombre
    return conn

def crear_tabla():
    conn = conectar()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT NOT NULL DEFAULT '',
            hecha INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
