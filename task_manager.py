import json
import os
from datetime import datetime

TASKS_FILE = 'tasks.json'
BACKUP_FILE = 'tasks_backup.json'

priorities = ["High", "Medium", "Low"]

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []

    try:
        with open(TASKS_FILE, "r") as file:
            tasks = json.load(file)
            return tasks

    except json.JSONDecodeError:
        print("Warning: The tasks file is corrupted.")

        if os.path.exists(BACKUP_FILE):
            os.remove(BACKUP_FILE)

        os.rename(TASKS_FILE, BACKUP_FILE)

        print("A backup has been created.")
        print("Starting with an empty task list.")

        return []

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    print("\nSelect Priority:")
    for i, priority in enumerate(priorities, start=1):
        print(f"{i}. {priority}")

    choice = input("Enter your choice (1-3): ")

    if choice not in ["1", "2", "3"]:
        print("Invalid priority choice.")
        return

    priority = priorities[int(choice) - 1]

    next_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": next_id,
        "title": title,
        "priority": priority,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d")
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task '{title}' added successfully!")

def list_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
        return

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (task["done"], priorities.index(task["priority"]))
    )

    print("\n========== YOUR TASKS ==========")

    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"

        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Priority: {task['priority']}")
        print(f"Status: {status}")
        print(f"Created At: {task['created_at']}")

    print("\n================================")

def mark_done(tasks):
    task_id = input("Enter task ID to mark as done: ")

    if not task_id.isdigit():
        print("Invalid ID. Please enter a number.")
        return

    task_id = int(task_id)

    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print("Task is already completed.")
                return

            task["done"] = True
            save_tasks(tasks)

            print("Task marked as completed!")
            return

    print("Task ID not found.")

def delete_task(tasks):
    task_id = input("Enter task ID to delete: ")

    if not task_id.isdigit():
        print("Invalid ID. Please enter a number.")
        return

    task_id = int(task_id)

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)

            print("Task deleted successfully!")
            return

    print("Task ID not found.")

def main():
    tasks = load_tasks()

    while True:
        print("\n====== TASK MANAGER ======")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            mark_done(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Thank you for using Task Manager!")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")

if __name__ == "__main__":
    main()