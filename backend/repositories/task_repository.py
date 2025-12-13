# Tipos para listas y valores opcionales
from typing import List, Optional

from domain.entities import Task

from domain.repositories import TaskRepository


# Implementación concreta del repositorio de tareas
# Usa almacenamiento en memoria (lista de Python)
class TaskRepositoryImpl(TaskRepository):

    def __init__(self):
        # Lista de tareas en memoria (simula una base de datos)
        self.tasks: List[Task] = [
            Task(1, "Aprender React"),
            Task(2, "Practicar Python")
        ]

        # Contador para generar IDs autoincrementales
        self.next_id = 3

    # Devuelve todas las tareas
    def list(self) -> List[Task]:
        return self.tasks

    # Busca una tarea por id
    # Retorna None si no la encuentra
    def get(self, task_id: int) -> Optional[Task]:
        return next((t for t in self.tasks if t.id == task_id), None)

    # Crea una nueva tarea
    def create(self, task: Task) -> Task:
        # Asigna un nuevo ID
        task.id = self.next_id
        self.next_id += 1

        # Guarda la tarea en memoria
        self.tasks.append(task)
        return task

    # Actualiza una tarea existente
    def update(self, task: Task) -> Optional[Task]:
        for i, t in enumerate(self.tasks):
            if t.id == task.id:
                self.tasks[i] = task
                return task
        return None

    # Elimina una tarea por ID
    def delete(self, task_id: int) -> bool:
        for t in self.tasks:
            if t.id == task_id:
                self.tasks.remove(t)
                return True
        return False
