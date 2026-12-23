import json


def show_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Enter the task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")

def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        task_index = int(input("Enter the task number to delete: ")) - 1
        if 0 <= task_index < len(tasks):
            del tasks[task_index]
            save_tasks(tasks)
            print("Task deleted successfully.")
        else:
            print("Invalid task number.")

def update_task(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        task_index = int(input("Enter the task number to update: ")) - 1
        if 0 <= task_index < len(tasks):
            new_task = input("Enter the new task: ")
            tasks[task_index] = new_task
            save_tasks(tasks)
            print("Task updated successfully.")
        else:
            print("Invalid task number.")

def load_tasks():
    try:
        with open('tasks.json', 'r') as file:
            tasks = json.load(file)
            return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open('tasks.json', 'w') as file:
        json.dump(tasks, file)

tasks = load_tasks()
print("TaskFlow")
print("1. Add Task.")
print("2. View Tasks.")
print("3. Exit.")
print("4. Delete Task.")
print("5. Update Task.")

while True:
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_task(tasks)
    elif choice == '2':
        show_tasks(tasks)
    elif choice == '3':
        print("Exiting...")
        break
    elif choice == '4':
        delete_task(tasks)
    elif choice == '5':
        update_task(tasks)
    else:
        print("Invalid choice. Please try again.")

        
