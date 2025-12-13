import React, { useState } from "react";
import './index.css';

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
  <div className="min-h-screen bg-gray-100 flex items-center justify-center">
    <div className="w-full max-w-md bg-white rounded-xl shadow-md p-6">

      <h1 className="text-2xl font-bold mb-4 text-gray-800 text-center">
        Lista de tareas
      </h1>

      <ul className="space-y-2 mb-4">
        {tasks.map((t) => (
          <li
            key={t.id}
            className="flex items-center justify-between bg-gray-50 border rounded-lg px-3 py-2"
          >
            <span className="text-gray-700">{t.title}</span>

            <div className="flex gap-2">
              <button
                onClick={() => updateTask(t.id)}
                className="text-sm px-3 py-1 rounded bg-yellow-400 hover:bg-yellow-500 text-white"
              >
                Editar
              </button>

              <button
                onClick={() => deleteTask(t.id)}
                className="text-sm px-3 py-1 rounded bg-red-500 hover:bg-red-600 text-white"
              >
                Eliminar
              </button>
            </div>
          </li>
        ))}
      </ul>

      <div className="flex gap-2">
        <input
          value={newTask}
          onChange={(e) => setNewTask(e.target.value)}
          placeholder="Nueva tarea"
          className="flex-1 border rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
        />

        <button
          onClick={addTask}
          className="px-4 py-2 rounded-lg bg-blue-500 hover:bg-blue-600 text-white font-medium"
        >
          Agregar
        </button>
      </div>

    </div>
  </div>
);

}

export default App;
