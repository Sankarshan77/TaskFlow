# TaskFlow – Full-Stack Task Management App

TaskFlow is a simple and intuitive full-stack task management application that helps users organize their daily activities. It allows users to create, view, edit, and delete tasks, with data stored persistently in a PostgreSQL database.

This project was built to practice full-stack development using Python, FastAPI, JavaScript, and PostgreSQL.

## Features

- **Add Tasks** – Create new tasks easily.
- **View Tasks** – Display all saved tasks.
- **Edit Tasks** – Update existing task titles.
- **Delete Tasks** – Remove tasks when they are no longer needed.
- **Database Persistence** – Store tasks in PostgreSQL.
- **REST API** – Communicate between the frontend and backend using FastAPI.

## Tech Stack

| Technology | Purpose |
|---|---|
| HTML5 | Frontend structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend functionality |
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Database |
| Psycopg | Python–PostgreSQL connection |
| Git & GitHub | Version control |

## Project Structure

```text
TaskFlow/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── app.py
├── database.py
├── main.py
├── test_database.py
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/TaskFlow.git
cd TaskFlow
```

### 2. Install dependencies

```bash
python -m pip install fastapi "uvicorn[standard]" "psycopg[binary]"
```

### 3. Configure PostgreSQL

- Install PostgreSQL.
- Create a database named `taskflow_db`.
- Create the `tasks` table:

```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    is_completed BOOLEAN NOT NULL DEFAULT FALSE
);
```

Configure your PostgreSQL connection credentials using environment variables. Never commit passwords or other secrets to GitHub.

### 4. Start the backend

```bash
python -m uvicorn app:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 5. Run the frontend

Open `frontend/index.html` using the VS Code Live Server extension.

The frontend will communicate with the FastAPI backend.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/tasks` | Retrieve all tasks |
| POST | `/tasks?title=...` | Create a task |
| PUT | `/tasks/{task_id}?title=...` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Learning Outcomes

Through this project, I practiced:

- Python functions and data structures.
- Working with PostgreSQL databases.
- Writing SQL queries.
- Building REST APIs using FastAPI.
- Connecting JavaScript frontend applications to a Python backend.
- Using asynchronous JavaScript and the Fetch API.
- Managing projects with Git and GitHub.

## Future Improvements

- [ ] Mark tasks as completed.
- [ ] Add task completion status to the frontend.
- [ ] Improve responsive design for mobile devices.
- [ ] Add user authentication.
- [ ] Add task categories and due dates.

## Author

**YOUR NAME**

GitHub: https://github.com/Sankarshan77

---

*Built with Python, JavaScript, FastAPI, and PostgreSQL.*
