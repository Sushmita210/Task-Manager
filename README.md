# Task Manager – Python CLI Application

A command-line task management application built using Python. It allows users to create, view, complete and delete tasks while maintaining persistent data using JSON file storage.

## Features

- Add tasks with High, Medium or Low priority.
- View tasks sorted by completion status and priority.
- Mark tasks as completed using their unique IDs.
- Delete tasks using their IDs.
- Automatically save tasks to a JSON file.
- Load previously saved tasks when the application starts.
- Handle missing or corrupted JSON files.
- Create a backup of corrupted task data.

## Technologies Used

- Python
- JSON
- File Handling
- OS Module
- Datetime Module

## Project Structure

```text
Task-Manager/
├── task_manager.py
├── tasks.json
├── tasks_backup.json
└── README.md
```

## How to Run

1. Clone this repository.
2. Open the project folder in VS Code.
3. Run:

```bash
python task_manager.py
```

## JSON File Format

Tasks are stored in `tasks.json` in the following format:

```json
[
    {
        "id": 1,
        "title": "Complete Python assignment",
        "priority": "High",
        "done": false,
        "created_at": "2026-12-30"
    }
]
```

## Error Handling

- If `tasks.json` does not exist, the application starts with an empty task list.
- If the JSON file is corrupted or contains invalid task data, the application warns the user and attempts to back it up as `tasks_backup.json`.
- The application starts with an empty task list instead of crashing.
- Invalid menu choices, priorities and task IDs are handled gracefully.

## Resetting Data

To reset the application, close it and delete `tasks.json`. The application will start with an empty task list the next time it runs.

**Note:** Deleting `tasks.json` permanently removes the saved tasks unless you have another copy.

## Persistence Demonstration

The application was tested across two separate runs:

- **Run 1:** Tasks were added and saved to `tasks.json` before exiting.
- **Run 2:** The application was restarted and previously saved tasks were successfully loaded.

## Author

Sushmita Mohapatra