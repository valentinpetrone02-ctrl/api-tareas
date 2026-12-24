import json
from pathlib import Path

from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import conectar, crear_tabla

crear_tabla()

app = FastAPI(title="API de Tareas")

ARCHIVO = Path("tareas.json")

def a_tarea(fila) -> dict:
    tarea = dict(fila)
    tarea["hecha"] = bool(tarea["hecha"])  # SQLite guarda 0 o 1
    return tarea

@app.get("/", include_in_schema=False)
def pagina_principal():
    return FileResponse("index.html")


@app.get("/editar", include_in_schema=False)
def pagina_editar():
    return FileResponse("editar.html")


class TareaNueva(BaseModel):
    titulo: str
    descripcion: str = ""
    hecha: bool = False


def leer_tareas() -> list[dict]:
    if not ARCHIVO.exists():
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_tareas(tareas: list[dict]) -> None:
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=2, ensure_ascii=False)


@app.get("/tareas")
def listar_tareas():
    conn = conectar()
    filas = conn.execute("SELECT * FROM tareas").fetchall()
    conn.close()
    return [a_tarea(f) for f in filas]


@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    conn = conectar()
    fila = conn.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()
    conn.close()
    if fila is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return a_tarea(fila)


@app.post("/tareas", status_code=201)
def crear_tarea(nueva: TareaNueva):
    conn = conectar()
    cursor = conn.execute(
    	"INSERT INTO tareas (titulo, descripcion, hecha) VALUES (?, ?, ?)",
    	(nueva.titulo, nueva.descripcion, nueva.hecha),
    )
    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()
    return obtener_tarea(nuevo_id)


@app.put("/tareas/{tarea_id}")
def actualizar_tarea(tarea_id: int, datos: TareaNueva):
    conn = conectar()
    conn.execute(
    	"UPDATE tareas SET titulo = ?, descripcion = ?, hecha = ? WHERE id = ?",
    	(datos.titulo, datos.descripcion, datos.hecha, tarea_id),
    )
    conn.commit()
    conn.close()
    return obtener_tarea(tarea_id) #da 404 si no existe la tarea


@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int):
    conn = conectar()
    cursor = conn.execute("DELETE FROM tareas WHERE id = ?", (tarea_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
    	raise HTTPException(status_code=404, detail="Tarea no encontrada")
