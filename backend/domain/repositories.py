# ABC permite crear clases abstractas (interfaces)
from abc import ABC, abstractmethod

# Tipos para listas y valores opcionales
from typing import List, Optional

# Importamos la entidad del dominio
from domain.entities import Task


# Esta clase define el contrato del repositorio de tareas, no contiene implementación, solo las reglas que deben cumplirse
class TaskRepository(ABC):

    # Devuelve todas las tareas
    @abstractmethod
    def list(self) -> List[Task]:
        pass

    # Obtiene una tarea por su id, Puede devolver None si no existe
    @abstractmethod
    def get(self, task_id: int) -> Optional[Task]:
        pass

    # Crea una nueva tarea
    # Recibe una entidad Task y devuelve la tarea creada
    @abstractmethod
    def create(self, task: Task) -> Task:
        pass

    # Actualiza una tarea existente
    # Devuelve la tarea actualizada o None si no existe
    @abstractmethod
    def update(self, task: Task) -> Optional[Task]:
        pass

    # Elimina una tarea por id
    # Retorna True si se eliminó, False si no existía
    @abstractmethod
    def delete(self, task_id: int) -> bool:
        pass
