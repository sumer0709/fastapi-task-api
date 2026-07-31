# Task API

A simple CRUD API built with **FastAPI** for managing tasks.  
Tasks are stored in memory, so data resets when the server restarts.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/sumer0709/fastapi-task-api.git
cd fastapi-task-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the server

```bash
fastapi dev main.py
```

API: `http://127.0.0.1:8000`  
Swagger UI: `http://127.0.0.1:8000/docs`

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example

```bash
curl -i http://localhost:8000/tasks/1
```

```text
HTTP/1.1 200 OK
date: Fri, 31 Jul 2026 15:46:17 GMT
server: uvicorn
content-length: 45
content-type: application/json

{"id":1,"title":"Learn FastAPI","done":false}
```

## Swagger UI

![Swagger UI](screenshots/swagger-ui.png)

## Requirements

- Python 3.10+