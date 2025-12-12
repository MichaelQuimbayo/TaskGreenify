import React, { useState } from "react";

function App() {
  // Lista fija inicial (no conectada al backend todavía)
  const [tasks, setTasks] = useState([
    { id: 1, title: "Aprender React" },
    { id: 2, title: "Practicar Python" }
  ]);



  const [newTask, setNewTask] = useState("");

  // Funciones incompletas: el candidato debe conectarlas al backend
  const addTask = () => {
    alert("Función de agregar tarea aún no implementada");
  };

  const deleteTask = (id) => {
    alert("Función de eliminar tarea aún no implementada");
  };

  const updateTask = (id) => {
    alert("Función de actualizar tarea aún no implementada");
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
