# Task API

A RESTful CRUD API built with **FastAPI** and **SQLite** for managing tasks.

Unlike the previous version that stored data in memory, this version uses a **SQLite database**, so all tasks persist even after restarting the server.

---

## Features

- CRUD operations for tasks
- FastAPI with automatic Swagger documentation
- SQLite database for persistent storage
- Automatic database and table creation
- Automatic seeding of three example tasks (only on first run)
- Request validation with proper HTTP status codes

---

## Tech Stack

- Python 3.10+
- FastAPI
- SQLite (sqlite3)
- Uvicorn
- Pydantic

---

## Why SQLite?

SQLite was chosen because:

- It requires **zero configuration**
- The database is stored in a **single file (`tasks.db`)**
- No separate database server is required
- Data persists after restarting the application
- Perfect for learning backend development and small projects

---

## Project Structure

```text
fastapi-task-api/
│
├── main.py
├── database.py
├── requirements.txt
├── README.md
└── tasks.db      # Automatically created
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/sumer0709/fastapi-task-api.git
cd fastapi-task-api
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
fastapi dev main.py
```

or

```bash
uvicorn main:app --reload
```

API

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Database

The application automatically:

- Creates `tasks.db` if it doesn't exist.
- Creates the `tasks` table if it doesn't exist.
- Seeds three sample tasks only when the table is empty.

No manual database setup is required.

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a task by ID |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

---

## Example SQL Query

```sql
SELECT * FROM tasks;
```

This query returns every task stored in the SQLite database.

---

## Example Response

```json
[
    {
        "id": 1,
        "title": "Learn FastAPI",
        "done": false
    },
    {
        "id": 2,
        "title": "Build CRUD API",
        "done": false
    }
]
```

---

## Screenshots

### Swagger UI

```
screenshots/swagger-ui.png
```

![Swagger UI](screenshots/swagger-ui.png)

### SQLite Database

Add a screenshot from **DB Browser for SQLite** showing the `tasks` table.

Example:

```
screenshots/database.png
```
![DB Browser SQLite](screenshots/database.png)

---

## Future Improvements

- Search tasks
- Filter by completion status
- Sorting
- Authentication
- PostgreSQL support
- Docker deployment

---

## Author

**Sumer Rath**

GitHub: https://github.com/sumer0709