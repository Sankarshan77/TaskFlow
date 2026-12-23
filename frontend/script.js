
const API_URL = "http://127.0.0.1:8000";

const message = document.getElementById("message");
const taskInput = document.getElementById("taskInput");
const addTaskBtn = document.getElementById("addTaskBtn");
const taskList = document.getElementById("taskList");

function showMessage(text) {
    message.textContent = text;
}

// Display a task with Edit and Delete buttons
function displayTask(task) {
    const li = document.createElement("li");

    const taskSpan = document.createElement("span");
    taskSpan.textContent = task.title;
    taskSpan.classList.add("task-text");

    // Delete button
    const deleteBtn = document.createElement("button");
    deleteBtn.textContent = "Delete";
    deleteBtn.classList.add("delete-btn");

    deleteBtn.addEventListener("click", async function() {
        try {
            const response = await fetch(
                `${API_URL}/tasks/${task.id}`,
                { method: "DELETE" }
            );

            if (!response.ok) {
                throw new Error("Delete failed");
            }

            showMessage("Task deleted successfully!");
            await loadTasks();

        } catch (error) {
            console.error(error);
            showMessage("Could not delete task.");
        }
    });

    // Edit button
    const editBtn = document.createElement("button");
    editBtn.textContent = "Edit";
    editBtn.classList.add("edit-btn");

    editBtn.addEventListener("click", async function() {
        const newTitle = prompt("Edit task:", task.title);

        if (newTitle === null || newTitle.trim() === "") {
            return;
        }

        try {
            const response = await fetch(
                `${API_URL}/tasks/${task.id}?title=${encodeURIComponent(newTitle.trim())}`,
                { method: "PUT" }
            );

            if (!response.ok) {
                throw new Error("Update failed");
            }

            showMessage("Task updated successfully!");
            await loadTasks();

        } catch (error) {
            console.error(error);
            showMessage("Could not update task.");
        }
    });

    li.appendChild(taskSpan);
    li.appendChild(deleteBtn);
    li.appendChild(editBtn);

    taskList.appendChild(li);
}

// Load tasks from PostgreSQL
async function loadTasks() {
    try {
        const response = await fetch(`${API_URL}/tasks`);

        if (!response.ok) {
            throw new Error("Could not load tasks");
        }

        const tasks = await response.json();

        taskList.innerHTML = "";

        tasks.forEach(function(task) {
            displayTask(task);
        });

    } catch (error) {
        console.error("Error loading tasks:", error);
        showMessage("Could not load tasks.");
    }
}

// Add a new task
async function addTask() {
    const taskText = taskInput.value.trim();

    if (taskText === "") {
        showMessage("Please enter a task.");
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/tasks?title=${encodeURIComponent(taskText)}`,
            { method: "POST" }
        );

        if (!response.ok) {
            throw new Error("Could not save task");
        }

        taskInput.value = "";
        showMessage("Task added successfully!");

        await loadTasks();

    } catch (error) {
        console.error("Error adding task:", error);
        showMessage("Could not save task.");
    }
}

// Add button event
addTaskBtn.addEventListener("click", addTask);

// Load saved tasks when page opens
loadTasks();
