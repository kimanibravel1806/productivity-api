from app import app
from config import db
from models import User, Task, user
from resources import tasks

with app.app_context():

    print("Creating database tables...")

    tasks.query.delete()
    user.query.delete()

    print("Creating sample users...")
    user1 = User(username="bravel")
    user1.password = "password123"

    user2 = User(username="john_doe")   
    user2.password = "password456"

db.session.add(user1)
db.session.add(user2)
db.session.commit()
print("Creating tasks...")

tasks = [
    Task(
        title="Finish Flask Lab",
        description="Complete the Flask lab assignment by tonight.",
        completed=False,
        user_id=user1.id
    ),
    Task(
        title="Read a book",
        description="Read 'The Great Gatsby' for literature class.",
        completed=False,
        user_id=user1.id
    ),
    Task(
        title="Grocery shopping",
        description="Buy milk, eggs, and bread from the supermarket.",
        completed=False,
        user_id=user2.id
    ),
]

db.session.add_all(tasks)
db.session.commit()
print("Database seeding completed.")