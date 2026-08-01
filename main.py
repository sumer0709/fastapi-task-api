from fastapi import FastAPI , HTTPException , Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel 
from typing import Optional
from database import init_db
app = FastAPI( title="Task API",
    description="A simple in-memory CRUD API for managing tasks.",
    version="1.0.0")
init_db()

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

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None
    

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

@app.get("/tasks" ,response_model=list[Task] , summary="Get all tasks" , description="Returns all tasks currently stored in memory.")
def get_tasks():
    return tasks

@app.get('/tasks/{task_id}', response_model=Task,summary="Get a task",description="Returns a single task by its ID.")
def get_tasks(task_id: int):
    for task in tasks:
        if task['id'] ==task_id:
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task {task_id} not found")  

@app.post('/tasks', status_code=status.HTTP_201_CREATED  ,  response_model=Task,summary="Create a task",description="Creates a new task with done set to false.")
def create_task(task: TaskCreate ):
    if not task.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")

    next_id = max(task['id'] for task in tasks) + 1 if tasks else 1
    new_task = {"id": next_id, "title": task.title, "done":False}
    tasks.append(new_task)
    return new_task

@app.put('/tasks/{task_id}', response_model=Task,summary="Update a task",description="Updates the title and/or completion status of a task.")
def update_task(task_id: int , updated_task:TaskUpdate):
    if updated_task.title is None and updated_task.done is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Request body must contain at least one field to update")
    if updated_task.title is not None and not updated_task.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")

    for task in tasks:
        if task['id'] == task_id:
            if updated_task.title is not None:
                task['title'] = updated_task.title
            if updated_task.done is not None:
                task['done'] = updated_task.done
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Task {task_id} not found")

@app.delete('/tasks/{task_id}', status_code=status.HTTP_204_NO_CONTENT ,  summary="Delete a task",description="Deletes a task by its ID.")
def delete_task(task_id: int):
    for task in tasks:
        if task['id'] == task_id:
            tasks.remove(task)
            return 
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task id not found")    

@app.get('/status' , summary="Get status of all tasks" , description="Gets status of all tasks")
def get_status():
    total = len(tasks)
    done=0
    open=0
    for task in tasks:
        if task['done']:
            done+=1
        else:
            open+=1
    return {"total": total , "done" : done , "open" : open}      