
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import get_tasks, add_task, update_task, delete_task

app = FastAPI(title="TaskFlow API")

# Allow communication with the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home route
@app.get("/")
def home():
    return {"message": "TaskFlow API is running!"}


# Get all tasks
@app.get("/tasks")
def read_tasks():
    tasks = get_tasks()

    return [
        {
            "id": task[0],
            "title": task[1],
            "is_completed": task[2]
        }
        for task in tasks
    ]


# Add a new task
@app.post("/tasks")
def create_task(title: str):
    if not title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    add_task(title.strip())

    return {"message": "Task added successfully!"}


# Update a task
@app.put("/tasks/{task_id}")
def edit_task(task_id: int, title: str):
    if not title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    update_task(task_id, title.strip())

    return {"message": "Task updated successfully!"}


# Delete a task
@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    delete_task(task_id)

    return {"message": "Task deleted successfully!"}

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import get_tasks, add_task, update_task, delete_task

app = FastAPI(title="TaskFlow API")

# Allow communication with the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home route
@app.get("/")
def home():
    return {"message": "TaskFlow API is running!"}


# Get all tasks
@app.get("/tasks")
def read_tasks():
    tasks = get_tasks()

    return [
        {
            "id": task[0],
            "title": task[1],
            "is_completed": task[2]
        }
        for task in tasks
    ]


# Add a new task
@app.post("/tasks")
def create_task(title: str):
    if not title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    add_task(title.strip())

    return {"message": "Task added successfully!"}


# Update a task
@app.put("/tasks/{task_id}")
def edit_task(task_id: int, title: str):
    if not title.strip():
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    update_task(task_id, title.strip())

    return {"message": "Task updated successfully!"}


# Delete a task
@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    delete_task(task_id)

    return {"message": "Task deleted successfully!"}
