import json
from pathlib import Path

from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tareas")

ARCHIVO = Path("tareas.json")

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
    return leer_tareas()


@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    for tarea in leer_tareas():
        if tarea["id"] == tarea_id:
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")


@app.post("/tareas", status_code=201)
def crear_tarea(nueva: TareaNueva):
    tareas = leer_tareas()
    nuevo_id = max((t["id"] for t in tareas), default=0) + 1
    tarea = {"id": nuevo_id, "titulo": nueva.titulo, "descripcion": nueva.descripcion, "hecha": nueva.hecha}
    tareas.append(tarea)
    guardar_tareas(tareas)
    return tarea


@app.put("/tareas/{tarea_id}")
def actualizar_tarea(tarea_id: int, datos: TareaNueva):
    tareas = leer_tareas()
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["titulo"] = datos.titulo
            tarea["descripcion"] = datos.descripcion
            tarea["hecha"] = datos.hecha
            guardar_tareas(tareas)
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")


@app.delete("/tareas/{tarea_id}", status_code=204)
def borrar_tarea(tarea_id: int):
    tareas = leer_tareas()
    restantes = [t for t in tareas if t["id"] != tarea_id]
    if len(restantes) == len(tareas):
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    guardar_tareas(restantes)
