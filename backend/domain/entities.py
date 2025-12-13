from dataclasses import dataclass

# Optional indica que una variable puede ser de un tipo o None
from typing import Optional


# Esta clase representa la entidad Task del dominio
# Es un objeto puro de negocio, sin lógica de Flask ni base de datos
@dataclass
class Task:
    # id puede ser None cuando la tarea aún no ha sido guardada y se asigna cuando se crea la tarea
    id: Optional[int]

    # title representa el nombre o descripción de la tarea
    title: str
