from fastapi import FastAPI , HTTPException , Request, status

app = FastAPI()

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Build CRUD API", "done": False},
    {"id": 3, "title": "Learn Swagger", "done": True},
]

@app.get("/")
def root():
    return {"name" : "Task Api",
            "version":"1.0",
            "endpoints": ["/tasks"]}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get('/tasks')
def get_tasks():
    return tasks

@app.get('/tasks/{task_id}')
def get_tasks(task_id: int):
    for task in tasks:
        if task['id'] ==task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task {task_id} not found")    