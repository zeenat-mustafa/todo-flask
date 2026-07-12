from flask import Blueprint, request, jsonify
import database

todos_bp = Blueprint("todos", __name__, url_prefix="/todos")


# CREATE
@todos_bp.route("/", methods=["POST"])
def create_todo():
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    new_todo = {
        "id": database.get_next_id(),
        "title": data["title"],
        "completed": data.get("completed", False)
    }
    database.todos.append(new_todo)
    return jsonify(new_todo), 201


# GET ALL
@todos_bp.route("/", methods=["GET"])
def get_todos():
    return jsonify(database.todos), 200


# GET ONE
@todos_bp.route("/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    for todo in database.todos:
        if todo["id"] == todo_id:
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404


# UPDATE
@todos_bp.route("/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.get_json()
    for todo in database.todos:
        if todo["id"] == todo_id:
            if "title" in data:
                todo["title"] = data["title"]
            if "completed" in data:
                todo["completed"] = data["completed"]
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404


# DELETE
@todos_bp.route("/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    for todo in database.todos:
        if todo["id"] == todo_id:
            database.todos.remove(todo)
            return jsonify({"message": "Todo deleted successfully"}), 200
    return jsonify({"error": "Todo not found"}), 404