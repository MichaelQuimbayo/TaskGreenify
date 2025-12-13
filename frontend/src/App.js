import React, { useState, useEffect } from "react";

function App() {
  // Lista fija inicial (no conectada al backend todavía)
  /*const [tasks, setTasks] = useState([
    { id: 1, title: "Aprender React" },
    { id: 2, title: "Practicar Python" }
  ]);*/

// Estado principal que almacena la lista de tareas
// Ahora inicia vacío porque los datos vienen del backend
  const [tasks, setTasks] = useState([]);

  // Estado para controlar el valor del input de nueva tarea
  const [newTask, setNewTask] = useState("");

// useEffect se ejecuta una sola vez cuando el componente se monta
// Se usa para traer las tareas desde el backend (GET /api/tasks)
//http://xxx:5000 es la dirección (URL base) donde está corriendo el backend, y el proxy es el puente que conecta el frontend con el backend
  useEffect(() => {
    fetch("/api/tasks")
    // Convertimos la respuesta a JSON
      .then(res => res.json())
      // Guardamos las tareas en el estado
      .then(data => setTasks(data));
  }, []);
  // Array vacío => solo se ejecuta al cargar el componente



  //const [newTask, setNewTask] = useState("");

  // Funciones incompletas: el candidato debe conectarlas al backend
  /*const addTask = () => {
    alert("Función de agregar tarea aún no implementada");
  };*/

// Función real para crear una nueva tarea
  const addTask = () => {
  // Evita enviar tareas vacías o solo con espacios
    if (!newTask.trim()) return;

    fetch("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      // Enviamos el título al backend
      body: JSON.stringify({ title: newTask })
    })
    // Recibimos la tarea creada
      .then(res => res.json())
      .then(task => {
      // Agregamos la nueva tarea al estado sin recargar la página
        setTasks([...tasks, task]);
        // Limpiamos el input
        setNewTask("");
      });
  };


  /*const deleteTask = (id) => {
    alert("Función de eliminar tarea aún no implementada");
  };*/

// Elimina una tarea por id
  const deleteTask = (id) => {
    fetch(`/api/tasks/${id}`, { method: "DELETE" })
    // Actualizamos el estado filtrando la tarea eliminada
      .then(() => setTasks(tasks.filter(t => t.id !== id)));
  };

  /*const updateTask = (id) => {
    alert("Función de actualizar tarea aún no implementada");
  };*/

// Actualiza el título de una tarea existente
  const updateTask = (id) => {

  // Pedimos el nuevo título al usuario
    const title = prompt("Nuevo título");
    if (!title) return;

    fetch(`/api/tasks/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title })
    })
      .then(res => res.json())
      .then(updated =>
      // Reemplazamos la tarea actualizada en el estado
        setTasks(tasks.map(t => t.id === id ? updated : t))
      );
  };

  return (
    <div style={{ margin: "20px" }}>
      <h1>Lista de tareas</h1>
      <ul>
        {tasks.map((t) => (
          <li key={t.id}>
            {t.title}
            <button onClick={() => deleteTask(t.id)}>Eliminar</button>
            <button onClick={() => updateTask(t.id)}>Editar</button>
          </li>
        ))}
      </ul>
      <input
        value={newTask}
        onChange={(e) => setNewTask(e.target.value)}
        placeholder="Nueva tarea"
      />
      <button onClick={addTask}>Agregar</button>
    </div>
  );
}

export default App;
