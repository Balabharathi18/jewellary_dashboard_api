from flask import Blueprint, jsonify, request
from ..extensions import db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    user = db.users.find_one({"email": data["email"]})
    if user and user["password"] == data["password"]:
        return jsonify({"message": "Login successful"})
    return jsonify({"error": "Invalid credentials"}), 401
