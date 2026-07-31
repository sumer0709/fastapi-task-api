from fastapi import FastAPI , HTTPException , Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel , Field 
app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": "Invalid request body"}
    )

class Task(BaseModel):
    id: int
    title: str
    done: bool

class TaskCreate(BaseModel):
    title: str

    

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

@app.post('/tasks', status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    if not task.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")

    next_id = max(task['id'] for task in tasks) + 1 if tasks else 1
    new_task = {"id": next_id, "title": task.title, "done":False}
    tasks.append(new_task)
    return new_task