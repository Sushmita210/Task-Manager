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
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid task data format.")

        required_fields = {"id", "title", "priority", "done", "created_at"}

        for task in tasks:
            if not isinstance(task, dict):
                raise ValueError("Invalid task record.")

            if not required_fields.issubset(task):
                raise ValueError("Missing task fields.")

            if (
                not isinstance(task["id"], int)
                or isinstance(task["id"], bool)
                or task["id"] <= 0
                or not isinstance(task["title"], str)
                or not task["title"].strip()
                or task["priority"] not in priorities
                or not isinstance(task["done"], bool)
                or not isinstance(task["created_at"], str)
            ):
                raise ValueError("Invalid task information.")
                
            datetime.strptime(task["created_at"], "%Y-%m-%d")

        task_ids = [task["id"] for task in tasks]

        if len(task_ids) != len(set(task_ids)):
            raise ValueError("Duplicate task IDs found.")

        return tasks

    except (json.JSONDecodeError, ValueError, UnicodeDecodeError):
        print("\nWarning: The tasks file is corrupted or invalid.")

        try:
            os.replace(TASKS_FILE, BACKUP_FILE)
            print("Corrupted file backed up as tasks_backup.json.")

        except OSError as error:
            print(f"Backup could not be created: {error}")

        print("Starting with an empty task list.")
        return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        return True

    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False

def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Task title cannot be empty.")
        return

    print("\nSelect Priority:")
    for i, priority in enumerate(priorities, start=1):
        print(f"{i}. {priority}")

    choice = input("Enter your choice (1-3): ").strip()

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

    if save_tasks(tasks):
        print(f"Task '{title}' added successfully!")
    else:
        tasks.pop()
        print("Task could not be saved.")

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
    task_id = input("Enter task ID to mark as done: ").strip()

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

            if save_tasks(tasks):
                print("Task marked as completed!")
            else:
                task["done"] = False
                print("Task could not be saved.")
            return

    print("Task ID not found.")

def delete_task(tasks):
    task_id = input("Enter task ID to delete: ").strip()

    if not task_id.isdigit():
        print("Invalid ID. Please enter a number.")
        return

    task_id = int(task_id)

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)

            if save_tasks(tasks):
                print("Task deleted successfully!")
            else:
                tasks.append(task)
                print("Task could not be saved.")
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