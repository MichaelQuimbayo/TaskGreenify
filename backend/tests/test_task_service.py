import pytest
from useCases.task_service import TaskService
from repositories.task_repository import TaskRepositoryImpl


@pytest.fixture
def repository():
    # Implementación real en memoria
    return TaskRepositoryImpl()


@pytest.fixture
def service(repository):
    return TaskService(repository)


def test_create_and_list_tasks(service):
    initial_count = len(service.list_tasks())

    task = service.create_task("Crear tarea")

    assert task.id is not None
    assert task.title == "Crear tarea"

    tasks = service.list_tasks()
    assert len(tasks) == initial_count + 1



def test_update_task(service):
    task = service.create_task("Tarea anterior")

    updated = service.update_task(task.id, "Tarea actualizada")

    assert updated is not None
    assert updated.title == "Tarea actualizada"


def test_delete_task(service):
    initial_count = len(service.list_tasks())

    task = service.create_task("Eliminar tarea")
    result = service.delete_task(task.id)

    assert result is True
    assert len(service.list_tasks()) == initial_count

