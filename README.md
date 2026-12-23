# To-Do List App (SQLite3)

A simple command-line To-Do List application built with Python and SQLite3.

This project is an improved version of my previous To-Do List application. Unlike the previous version, which used a regular Python list to store tasks, this version uses an **SQLite3 database** to save and manage data.

## Features

- Add new tasks.
- Display all tasks.
- Delete tasks by ID.
- Edit task titles.
- Complete and restore tasks.
- View task statistics.

## Project Structure

```text
todo_sqlite/
│
├── main.py
└── app/
    ├── __init__.py
    └── tasks.py
```

- **main.py** — handles the main menu, user input, and application flow.
- **tasks.py** — contains all task management functions and SQLite database operations.

The application is divided into separate functions, with each function responsible for a specific operation. Some sections, such as displaying tasks, also have their own small menus.

## Database

The project uses **SQLite3** to store tasks in a database (`app/todo.db`).

The `tasks` table contains three columns:

- `id` — unique task ID.
- `task` — task title.
- `status` — `In Progress` or `Completed`.

SQL queries are used to add, retrieve, update, delete, and count tasks.

## Technologies

- Python 3
- SQLite3
- SQL

## How to Run

```bash
git clone <repository-url>
cd todo_sqlite
python main.py
```

The database table is created automatically when the application starts.

## What I Learned

- Working with SQLite3 databases.
- Writing SQL queries.
- Performing CRUD operations.
- Connecting Python applications to databases.
- Organizing code into separate modules and functions.
