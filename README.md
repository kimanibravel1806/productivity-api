# Productivity API

## Project Description

Productivity API is a Flask REST API that allows users to securely manage their personal tasks. Users can create an account, log in using JSON Web Tokens (JWT), and perform CRUD operations on their own tasks. The API also includes pagination and protects all task routes so that users can only access their own data.

## Repository

GitHub: https://github.com/kimanibravel1806/productivity-api

---

## Features

- User registration
- User login with JWT authentication
- Protected routes
- Create, Read, Update and Delete (CRUD) operations for tasks
- Pagination for task listing
- Password hashing using Flask-Bcrypt
- Database migrations using Flask-Migrate
- Database seeding with sample data

---

## Technologies Used

- Python 3.8
- Flask
- Flask SQLAlchemy
- Flask RESTful
- Flask JWT Extended
- Flask Bcrypt
- Marshmallow
- Flask Migrate
- SQLite

---

## Installation

Clone the repository:

```bash
git clone https://github.com/kimanibravel1806/productivity-api.git
```

Navigate into the project folder:

```bash
cd productivity-api
```

Install the project dependencies:

```bash
pipenv install
```

Activate the virtual environment:

```bash
pipenv shell
```

---

## Database Setup

Initialize migrations (only required the first time):

```bash
flask db init
```

Create a migration:

```bash
flask db migrate -m "Initial migration"
```

Apply the migration:

```bash
flask db upgrade
```

Seed the database:

```bash
python seed.py
```

---

## Running the Application

Start the Flask server:

```bash
python app.py
```

The API will run at:

```
http://127.0.0.1:5000
```

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/signup` | Register a new user |
| POST | `/login` | Login and receive a JWT access token |
| GET | `/me` | Return the authenticated user's information |

### Tasks

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/tasks` | Get all tasks for the logged-in user |
| POST | `/tasks` | Create a new task |
| GET | `/tasks/<id>` | Retrieve a single task |
| PATCH | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

---

## Pagination

The task endpoint supports pagination.

Example:

```
GET /tasks?page=1&per_page=5
```

---

## Seed Data

To populate the database with sample users and tasks, run:

```bash
python seed.py
```

---

## Project Structure

```
productivity-api/
│
├── app.py
├── config.py
├── seed.py
├── Pipfile
├── README.md
├── models/
├── resources/
├── schemas/
├── migrations/
└── tests/
```

---

## Future Improvements

- Add due dates for tasks
- Add task categories
- Add search and filtering
- Add task reminders

---

## Author

**Bravel Kimani Kuria**