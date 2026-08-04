from flask import request
from flask_restful import Resource
from flask_jwt_extended import (
    create_access_token,
    get_jwt_identity,
    jwt_required
)

from config import db
from models import User
from schemas.user_schema import user_schema


class Signup(Resource):

    def post(self):
        data = request.get_json()

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return {
                "message": "Username and password are required."
            }, 400

        existing_user = User.query.filter_by(username=username).first()

        if existing_user:
            return {
                "message": "Username already exists."
            }, 409

        user = User(username=username)
        user.password = password

        db.session.add(user)
        db.session.commit()

        return user_schema.dump(user), 201


class Login(Resource):

    def post(self):
        data = request.get_json()

        username = data.get("username")
        password = data.get("password")

        user = User.query.filter_by(username=username).first()

        if not user or not user.authenticate(password):
            return {
                "message": "Invalid username or password."
            }, 401

        access_token = create_access_token(identity=user.id)

        return {
            "access_token": access_token,
            "user": user_schema.dump(user)
        }, 200


class Me(Resource):

    @jwt_required()
    def get(self):
        user_id = get_jwt_identity()

        user = User.query.get(user_id)

        if not user:
            return {
                "message": "User not found."
            }, 404

        return user_schema.dump(user), 200