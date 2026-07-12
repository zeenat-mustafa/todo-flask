from flask import Blueprint, request, jsonify
import database
from auth import hash_password, verify_password, create_access_token

users_bp = Blueprint("users", __name__)


@users_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data or "username" not in data or "password" not in data:
        return jsonify({"error": "Username and password required"}), 400

    for user in database.users:
        if user["username"] == data["username"]:
            return jsonify({"error": "Username already exists"}), 400

    new_user = {
        "username": data["username"],
        "hashed_password": hash_password(data["password"])
    }
    database.users.append(new_user)
    return jsonify({"message": "User registered successfully"}), 201


@users_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or "username" not in data or "password" not in data:
        return jsonify({"error": "Username and password required"}), 400

    for user in database.users:
        if user["username"] == data["username"]:
            if verify_password(data["password"], user["hashed_password"]):
                token = create_access_token(data={"sub": user["username"]})
                return jsonify({"access_token": token, "token_type": "bearer"}), 200

    return jsonify({"error": "Invalid username or password"}), 401