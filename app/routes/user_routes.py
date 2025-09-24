from flask import Blueprint, jsonify, request
from ..extensions import db

user_bp = Blueprint("users", __name__)

@user_bp.route("/", methods=["GET"])
def get_users():
    users = list(db.users.find({}, {"_id": 0}))
    return jsonify(users)

@user_bp.route("/", methods=["POST"])
def create_user():
    data = request.json
    db.users.insert_one(data)
    return jsonify({"message": "User created"}), 201
