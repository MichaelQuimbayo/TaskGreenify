from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista fija de tareas en memoria
tasks = [
    {"id": 1, "title": "Aprender React"},
    {"id": 2, "title": "Practicar Python"}
]

# ✅ GET ya implementado
@app.route("/api/tasks", methods=["GET"])
def get_tasks():

    return jsonify(tasks)

# ❌ POST aún no implementado
@app.route("/api/tasks", methods=["POST"])
def add_task():
    return jsonify(
        {"error": "Not implemented"}), 501


# ❌ PUT aún no implementado
@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    return jsonify({"error": "Not implemented"}), 501

# ❌ DELETE aún no implementado
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    return jsonify({"error": "Not implemented"}), 501

if __name__ == "__main__":
    app.run(debug=True)
