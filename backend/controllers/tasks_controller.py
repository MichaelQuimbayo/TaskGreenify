from flask import Blueprint, request, jsonify
from repositories.task_repository import TaskRepositoryImpl
from useCases.task_service import TaskService

# Creamos un Blueprint para las rutas de tareas
# url_prefix define que todas las rutas empiezan con /api/tasks
tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")

# Creamos la instancia del repositorio
# Aquí podríamos cambiar la implementación sin afectar al resto del código
repo = TaskRepositoryImpl()

# Inyectamos el repositorio en el servicio
# El servicio coordina la lógica de negocio usando el repositorio
service = TaskService(repo)


# Obtiene la lista de todas las tareas
@tasks_bp.route("", methods=["GET"])
def get_tasks():
    # Llamamos al caso de uso para listar las tareas
    tasks = service.list_tasks()

    # Convertimos cada entidad Task a diccionario para poder enviarla como JSON
    return jsonify([task.__dict__ for task in tasks])


# Crea una nueva tarea
@tasks_bp.route("", methods=["POST"])
def create_task():
    # Obtenemos el JSON enviado desde el frontend
    data = request.get_json()

    # Creamos la tarea usando el servicio
    task = service.create_task(data["title"])

    # Retornamos la tarea creada con código 201 (Created)
    return jsonify(task.__dict__), 201


# Actualiza el título de una tarea existente
@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    # Leemos los datos enviados desde el frontend
    data = request.get_json()

    # Intentamos actualizar la tarea
    task = service.update_task(task_id, data["title"])

    # Si no existe la tarea, retornamos error 404
    if not task:
        return {"error": "Not found"}, 404

    # Si existe, retornamos la tarea actualizada
    return jsonify(task.__dict__)


# Elimina una tarea por su ID
@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    # Intentamos eliminar la tarea
    ok = service.delete_task(task_id)

    # Si no existe, retornamos error 404
    if not ok:
        return {"error": "Not found"}, 404

    # Si se elimina correctamente, retornamos un mensaje
    return {"message": "Deleted"}
