
import psycopg


# Connect to PostgreSQL
def get_connection():
    connection = psycopg.connect(
        host="localhost",
        dbname="taskflow_db",
        user="postgres",
        password="admin",
        port="5432"
    )

    return connection


# Add a new task
def add_task(title):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (title) VALUES (%s)",
        (title,)
    )

    connection.commit()

    cursor.close()
    connection.close()


# View all tasks
def get_tasks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id")

    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    return tasks


# Update a task
def update_task(task_id, new_title):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET title = %s WHERE id = %s",
        (new_title, task_id)
    )

    connection.commit()

    cursor.close()
    connection.close()


# Delete a task
def delete_task(task_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()
