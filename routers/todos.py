from flask import Blueprint, request, jsonify
import database
from auth import token_required

todos_bp = Blueprint("todos", __name__, url_prefix="/todos")


# CREATE
@todos_bp.route("/", methods=["POST"])
@token_required
def create_todo(current_user):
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


@todos_bp.route("/", methods=["GET"])
@token_required
def get_todos(current_user):
    return jsonify(database.todos), 200


@todos_bp.route("/<int:todo_id>", methods=["GET"])
@token_required
def get_todo(current_user, todo_id):
    for todo in database.todos:
        if todo["id"] == todo_id:
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404


@todos_bp.route("/<int:todo_id>", methods=["PUT"])
@token_required
def update_todo(current_user, todo_id):
    data = request.get_json()
    for todo in database.todos:
        if todo["id"] == todo_id:
            if "title" in data:
                todo["title"] = data["title"]
            if "completed" in data:
                todo["completed"] = data["completed"]
            return jsonify(todo), 200
    return jsonify({"error": "Todo not found"}), 404


@todos_bp.route("/<int:todo_id>", methods=["DELETE"])
@token_required
def delete_todo(current_user, todo_id):
    for todo in database.todos:
        if todo["id"] == todo_id:
            database.todos.remove(todo)
            return jsonify({"message": "Todo deleted successfully"}), 200
    return jsonify({"error": "Todo not found"}), 404