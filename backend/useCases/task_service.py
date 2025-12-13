from domain.entities import Task

# Interfaz del repositorio (abstracción)
from domain.repositories import TaskRepository


# Caso de uso / Servicio de aplicación
# Contiene la lógica de negocio
class TaskService:

    # El servicio recibe una abstracción, no una implementación concreta
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    # Caso de uso: listar todas las tareas
    def list_tasks(self):
        return self.repository.list()

    # Caso de uso: crear una nueva tarea
    def create_task(self, title: str):
        # Regla de negocio: el título es obligatorio
        if not title:
            raise ValueError("El titulo es requerido")

        # Se crea la entidad Task sin ID (el repo lo asigna)
        return self.repository.create(Task(None, title))

    # Caso de uso: actualizar una tarea existente
    def update_task(self, task_id: int, title: str):
        # Primero se valida que la tarea exista
        task = self.repository.get(task_id)
        if not task:
            return None

        # Se modifica la entidad
        task.title = title

        # Se persiste el cambio
        return self.repository.update(task)

    # Caso de uso: eliminar una tarea
    def delete_task(self, task_id: int):
        return self.repository.delete(task_id)