# API de Tareas

API para crear, ver, editar y borrar tareas, hecha con Python, FastAPI y SQLite.

![Página principal](img/inicio.png)

![Página editar](img/editar.png)

## Funcionalidades
- CRUD completo de tareas (título, descripción y estado)
- Página principal con la lista y formulario de alta
- Página separada de edición
- Documentación interactiva de la API en `/docs`

## Tecnologías
- Python 3 y FastAPI
- HTML, CSS y JavaScript (fetch)
- Almacenamiento en archivo JSON

## Cómo correrlo
```bash
git clone git@github.com:valentinpetrone02-ctrl/api-tareas.git
cd api-tareas
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn
uvicorn main:app --reload
```
- Aplicación: http://127.0.0.1:8000
- Documentación de la API: http://127.0.0.1:8000/docs

La base de datos `tareas.db` se crea sola al arrancar.

## Endpoints
| Método | Ruta | Descripción |
|---|---|---|
| GET | /tareas | Lista todas las tareas |
| GET | /tareas/{id} | Obtiene una tarea |
| POST | /tareas | Crea una tarea |
| PUT | /tareas/{id} | Actualiza una tarea |
| DELETE | /tareas/{id} | Borra una tarea |

## Próximos pasos
- Cambiar SQLite por un servidor en PostgreSQL
- Autenticación de usuarios
