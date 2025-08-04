from app.models import User
from app.db import db
from werkzeug.security import generate_password_hash, check_password_hash
from app.utils.validators import is_valid_email
from flask import abort

def get_all_users():
    return User.query.all()

def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        abort(404, "User not found")
    return user

def create_user(data):
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    if not all([name, email, password]) or not is_valid_email(email):
        abort(400, "Invalid input")
    if User.query.filter_by(email=email).first():
        abort(400, "Email already exists")
    hashed_password = generate_password_hash(password)
    user = User(name=name, email=email, password=hashed_password)
    db.session.add(user)
    db.session.commit()
    return user

def update_user(user_id, data):
    user = get_user(user_id)
    if "name" in data:
        user.name = data["name"]
    if "email" in data and is_valid_email(data["email"]):
        user.email = data["email"]
    db.session.commit()
    return user

def delete_user(user_id):
    user = get_user(user_id)
    db.session.delete(user)
    db.session.commit()

def authenticate(email, password):
    user = User.query.filter_by(email=email).first()
    if user and check_password_hash(user.password, password):
        return user
    abort(401, "Invalid credentials")
