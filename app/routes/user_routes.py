from flask import Blueprint, request, jsonify
from app.services import user_service

bp = Blueprint("users", __name__)

@bp.route("/users", methods=["GET"])
def list_users():
    users = user_service.get_all_users()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users])

@bp.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = user_service.get_user(user_id)
    return jsonify({"id": user.id, "name": user.name, "email": user.email})

@bp.route("/users", methods=["POST"])
def add_user():
    user = user_service.create_user(request.json)
    return jsonify({"id": user.id, "name": user.name, "email": user.email}), 201

@bp.route("/user/<int:user_id>", methods=["PUT"])
def modify_user(user_id):
    user = user_service.update_user(user_id, request.json)
    return jsonify({"id": user.id, "name": user.name, "email": user.email})

@bp.route("/user/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):
    user_service.delete_user(user_id)
    return '', 204

@bp.route("/login", methods=["POST"])
def login():
    data = request.json
    user = user_service.authenticate(data.get("email"), data.get("password"))
    return jsonify({"message": "Login successful", "user_id": user.id})
