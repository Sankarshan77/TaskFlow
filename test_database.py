from database import add_task, get_tasks, update_task, delete_task

# Add a task
add_task("Practice PostgreSQL")

# Display tasks
print("\nTasks before update:")
for task in get_tasks():
    print(task)

# Update task with ID 1
update_task(1, "Learn Python and PostgreSQL")

# Display updated tasks
print("\nTasks after update:")
for task in get_tasks():
    print(task)

# Delete task with ID 1
delete_task(1)

# Display remaining tasks
print("\nTasks after deletion:")
for task in get_tasks():
    print(task)