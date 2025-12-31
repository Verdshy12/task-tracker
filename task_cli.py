#!/usr/bin/env python3
import sys
import json
import os
from datetime import datetime

# --- Colors Class for Output ---
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'      # For Todo
    GREEN = '\033[92m'     # For Done / Success
    YELLOW = '\033[93m'    # For In-progress
    RED = '\033[91m'       # For Errors / Deleted
    RESET = '\033[0m'      # Reset to default

# --- Configuration ---
TASK_FILE = 'tasks.json'

# --- Helper Functions ---

def load_tasks():
    """Reads tasks from the JSON file. Returns a list."""
    if not os.path.exists(TASK_FILE):
        return []
    try:
        with open(TASK_FILE, 'r') as f:
            content = f.read()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    """Writes the list of tasks to the JSON file."""
    try:
        with open(TASK_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
    except IOError as e:
        print(f"{Colors.RED}Error saving tasks: {e}{Colors.RESET}")

def get_current_time():
    """Returns current time in ISO format."""
    return datetime.now().isoformat()

# --- Core Task Functions ---

def add_task(description):
    tasks = load_tasks()
    new_id = 1 if not tasks else max(t['id'] for t in tasks) + 1

    new_task = {
        "id": new_id,
        "description": description,
        "status": "todo",
        "createdAt": get_current_time(),
        "updatedAt": get_current_time()
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"{Colors.GREEN}Task added successfully (ID: {new_id}){Colors.RESET}")

def update_task(task_id, new_description):
    tasks = load_tasks()
    found = False
    for task in tasks:
        if task['id'] == task_id:
            task['description'] = new_description
            task['updatedAt'] = get_current_time()
            found = True
            break

    if found:
        save_tasks(tasks)
        print(f"{Colors.GREEN}Task {task_id} updated successfully.{Colors.RESET}")
    else:
        print(f"{Colors.RED}Task with ID {task_id} not found.{Colors.RESET}")

def delete_task(task_id):
    tasks = load_tasks()
    initial_count = len(tasks)
    tasks = [t for t in tasks if t['id'] != task_id]

    if len(tasks) < initial_count:
        save_tasks(tasks)
        print(f"{Colors.GREEN}Task {task_id} deleted successfully.{Colors.RESET}")
    else:
        print(f"{Colors.RED}Task with ID {task_id} not found.{Colors.RESET}")

def mark_task(task_id, status):
    tasks = load_tasks()
    found = False
    for task in tasks:
        if task['id'] == task_id:
            task['status'] = status
            task['updatedAt'] = get_current_time()
            found = True
            break

    if found:
        save_tasks(tasks)
        print(f"{Colors.GREEN}Task {task_id} marked as {status}.{Colors.RESET}")
    else:
        print(f"{Colors.RED}Task with ID {task_id} not found.{Colors.RESET}")

def list_tasks(status_filter=None):
    tasks = load_tasks()

    if not tasks:
        print(f"{Colors.YELLOW}No tasks found.{Colors.RESET}")
        return

    # Print Header
    print(f"{Colors.HEADER}{'ID':<5} {'Status':<25} {'Created':<12} {'Description'}{Colors.RESET}")
    print("-" * 60)

    for task in tasks:
        if status_filter and task['status'] != status_filter:
            continue

        # Determine Color based on status
        if task['status'] == 'done':
            color = Colors.GREEN
        elif task['status'] == 'in-progress':
            color = Colors.YELLOW
        else: # todo
            color = Colors.BLUE

        # Format status string FIRST to maintain table alignment
        status_display = f"{task['status']:<15}"
        colored_status = f"{color}{status_display}{Colors.RESET}"

        created_date = task['createdAt'][:10]
        print(f"{task['id']:<5} {colored_status} {created_date:<12} {task['description']}")

# --- Main Execution ---

def main():
    if len(sys.argv) < 2:
        print("Usage: task-cli <command> [arguments]")
        return

    command = sys.argv[1]

    try:
        if command == "add":
            if len(sys.argv) < 3:
                print(f"{Colors.RED}Error: Description required.{Colors.RESET}")
            else:
                add_task(sys.argv[2])

        elif command == "update":
            if len(sys.argv) < 4:
                print(f"{Colors.RED}Error: ID and New Description required.{Colors.RESET}")
            else:
                update_task(int(sys.argv[2]), sys.argv[3])

        elif command == "delete":
            if len(sys.argv) < 3:
                print(f"{Colors.RED}Error: ID required.{Colors.RESET}")
            else:
                delete_task(int(sys.argv[2]))

        elif command == "mark-in-progress":
            if len(sys.argv) < 3:
                print(f"{Colors.RED}Error: ID required.{Colors.RESET}")
            else:
                mark_task(int(sys.argv[2]), "in-progress")

        elif command == "mark-done":
            if len(sys.argv) < 3:
                print(f"{Colors.RED}Error: ID required.{Colors.RESET}")
            else:
                mark_task(int(sys.argv[2]), "done")

        elif command == "list":
            status_filter = sys.argv[2] if len(sys.argv) > 2 else None
            if status_filter not in [None, "done", "todo", "in-progress"]:
                print(f"{Colors.RED}Error: Invalid filter. Use done, todo, or in-progress.{Colors.RESET}")
            else:
                list_tasks(status_filter)

        else:
            print(f"{Colors.RED}Unknown command: {command}{Colors.RESET}")

    except ValueError:
        print(f"{Colors.RED}Error: Task ID must be a number.{Colors.RESET}")

if __name__ == "__main__":
    main()
