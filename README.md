
# Task Tracker CLI

A simple, command-line interface (CLI) application for tracking and managing tasks. Built with Python using the standard library (no external dependencies required).

This project is a solution to the **Task Tracker** challenge on [roadmap.sh](https://roadmap.sh/projects/task-tracker).

## Features

* **CRUD Operations:** Add, Update, and Delete tasks.
* **Status Tracking:** Mark tasks as `todo`, `in-progress`, or `done`.
* **Filtering:** List all tasks or filter by status.
* **Data Persistence:** Tasks are saved automatically to a `tasks.json` file in the same directory.
* **Color-Coded Output:** Visual feedback for task statuses and errors using ANSI escape codes.

## Prerequisites

* **Python 3.x** installed on your machine.

## Installation

1.  Clone this repository:
    ```bash
    git clone [https://github.com/verdshy12/task-tracker-cli.git](https://github.com/verdshy12/task-tracker-cli.git)
    cd task-tracker-cli
    ```

2.  Ensure the script is executable (Linux/Mac):
    ```bash
    chmod +x task_cli.py
    ```

## Usage

You can run the application directly using Python.

### 1. Adding a Task
Create a new task. The description must be in quotes.

    python task_cli.py add "Buy groceries"
    
### 2. Listing Tasks
View all tasks or filter by their current status.

        # List all tasks
        python task_cli.py list

 List tasks by specific status
    python task_cli.py list done
    python task_cli.py list todo
    python task_cli.py list in-progress
### 3. Updating a Task
Modify the description of an existing task using its ID.

  Usage: python task_cli.py update <ID> <New Description>

    python task_cli.py update 1 "Buy groceries and cook dinner"
### 4. Changing Task Status
Move tasks between stages using their ID.

 Mark as In Progress
            
    python task_cli.py mark-in-progress 1

 Mark as Done

    python task_cli.py mark-done 1
## 5. Deleting a Task
Permanently remove a task.

    python task_cli.py delete 1
    
Optional: Creating a Short Command (Alias)
To run the tool as task-cli instead of typing python task_cli.py every time:

Linux / Mac (Bash/Zsh): Add this line to your .bashrc or .zshrc file:

    alias task-cli="python3 /path/to/your/directory/task_cli.py"
Windows (Batch): Create a task-cli.bat file in the project folder with this content:

    @echo off
    python "%~dp0task_cli.py" %*
    
Then add the folder to your system PATH.

Project Structure
task_cli.py: The main application logic.

tasks.json: The database file (automatically created when you add your first task).

README.md: Project documentation

### License
This project is open source and available under the MIT License.
