from flask import Flask, request, jsonify
from flask_cors import CORS
import json, os

app = Flask(__name__)
CORS(app)

DB_FILE = "db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({"tasks": []}, f)
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/tasks", methods=["GET"])
def get_tasks():
    db = load_db()
    return jsonify(db["tasks"])

@app.route("/tasks", methods=["POST"])
def add_task():
    db = load_db()
    task = request.json
    task["id"] = int(os.urandom(3).hex(), 16)
    task["completed"] = False
    db["tasks"].append(task)
    save_db(db)
    return jsonify(task)

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    db = load_db()
    db["tasks"] = [t for t in db["tasks"] if t["id"] != id]
    save_db(db)
    return jsonify({"message": "Task deleted"})

@app.route("/tasks/<int:id>", methods=["PATCH"])
def toggle_task(id):
    db = load_db()
    for task in db["tasks"]:
        if task["id"] == id:
            task["completed"] = not task["completed"]
    save_db(db)
    return jsonify({"message": "Task updated"})

@app.route("/")
def home():
    return "Task Manager API is running!"

if __name__ == "__main__":
    app.run(debug=True)
