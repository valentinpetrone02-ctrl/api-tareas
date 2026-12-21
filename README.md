# API de Tareas

API REST para gestionar tareas, hecha con Python y FastAPI.
Guarda los datos en un archivo JSON.

![Documentación](img/docs.png)

## Tecnologías
- Python 3
- FastAPI
- Uvicorn

## Cómo correrlo
```bash
git clone git@github.com:valentinpetrone02-ctrl/api-tareas.git
cd api-tareas
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Documentación interactiva en http://127.0.0.1:8000/docs

## Endpoints
| Método | Ruta | Descripción |
|---|---|---|
| GET | /tareas | Lista todas las tareas |
| GET | /tareas/{id} | Obtiene una tarea |
| POST | /tareas | Crea una tarea |
| PUT | /tareas/{id} | Actualiza una tarea |
| DELETE | /tareas/{id} | Borra una tarea |
