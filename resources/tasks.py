from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity

from config import db
from models import Task
from schemas.task_schema import task_schema, tasks_schema


class TaskList(Resource):

    @jwt_required()
    def get(self):
        user_id = int(get_jwt_identity())

        page = request.args.get("page", default=1, type=int)
        per_page = request.args.get("per_page", default=5, type=int)

        pagination = db.paginate(
            Task.query.filter_by(user_id=user_id).order_by(Task.id.desc()),
            page=page,
            per_page=per_page,
            error_out=False
        )

        return {
            "tasks": tasks_schema.dump(pagination.items),
            "page": pagination.page,
            "pages": pagination.pages,
            "total": pagination.total
        }, 200

    @jwt_required()
    def post(self):
        data = request.get_json()

        if not data.get("title"):
            return {"message": "Title is required."}, 400

        task = Task(
            title=data["title"],
            description=data.get("description", ""),
            completed=False,
            user_id=int(get_jwt_identity())
        )

        db.session.add(task)
        db.session.commit()

        return task_schema.dump(task), 201


class TaskResource(Resource):

    @jwt_required()
    def get(self, task_id):
        task = Task.query.filter_by(
            id=task_id,
            user_id=int(get_jwt_identity())
        ).first()

        if not task:
            return {"message": "Task not found."}, 404

        return task_schema.dump(task), 200

    @jwt_required()
    def patch(self, task_id):
        task = Task.query.filter_by(
            id=task_id,
            user_id=int(get_jwt_identity())
        ).first()

        if not task:
            return {"message": "Task not found."}, 404

        data = request.get_json()

        if "title" in data:
            task.title = data["title"]

        if "description" in data:
            task.description = data["description"]

        if "completed" in data:
            task.completed = data["completed"]

        db.session.commit()

        return task_schema.dump(task), 200

    @jwt_required()
    def delete(self, task_id):
        task = Task.query.filter_by(
            id=task_id,
            user_id=int(get_jwt_identity())
        ).first()

        if not task:
            return {"message": "Task not found."}, 404

        db.session.delete(task)
        db.session.commit()

        return {"message": "Task deleted successfully."}, 200