from flask import Flask
from flask_restful import Api

from config import db, migrate, bcrypt, jwt
from models import User, Task

from resources.auth import Signup, Login, Me
from resources.tasks import TaskList, TaskResource

app = Flask(__name__)
api = Api(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///productivity.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = "productivity-secret-key"

db.init_app(app)
migrate.init_app(app, db)
bcrypt.init_app(app)
jwt.init_app(app)

api.add_resource(Signup, "/signup")
api.add_resource(Login, "/login")
api.add_resource(Me, "/me")
api.add_resource(TaskList, "/tasks")
api.add_resource(TaskResource, "/tasks/<int:task_id>")

@app.route("/")
def home():
    return {
        "message": "Welcome to the Productivity API!"
    }


if __name__ == "__main__":
    app.run(debug=True)