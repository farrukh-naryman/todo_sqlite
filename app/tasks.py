import sqlite3

completed = "Completed"
in_progress = "In Progress"

# Database connection
def connect_db():
    conn = sqlite3.connect("app/todo.db")
    return conn

# Create table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# Show tasks function
def print_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    if tasks:
        for i in tasks:
            print("ID:", i[0], "|", "Task:", i[1], "|", "Status:", i[2])
    else:
        print("There is no task")

    conn.close()

# 1 task
def add_task():
    print("\n╭──────────────────────────────╮")
    print("│           ADD TASK           │")
    print("╰──────────────────────────────╯")

    task_name = input("Type task name: ")

    if task_name:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tasks (task, status) VALUES (?, ?)",
            (task_name, in_progress)
        )

        conn.commit()
        conn.close()

        print("Task is added!")
    else:
        print("Task name cannot be empty!")

# 2 task
def show_tasks():
    while True:
        print("\n╭──────────────────────────────╮")
        print("│          ALL TASKS           │")
        print("╰──────────────────────────────╯")

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()

        if tasks:
            for i in tasks:
                print("ID:", i[0], "|", "Task:", i[1], "|", "Status:", i[2])
        else:
            print("There is no task")

        conn.close()

        print("\n╭──────────────────────────────╮")
        print("│ 1. Refresh Tasks             │")
        print("│ 0. Back to Main Menu         │")
        print("╰──────────────────────────────╯")

        choose = input("Choose an option: ")

        if choose == "1":
            continue

        elif choose == "0":
            return

        else:
            print("Try again!")

# 3 task
def delete_task():

    while True:
        print("\n╭──────────────────────────────╮")
        print("│         DELETE TASK          │")
        print("╰──────────────────────────────╯")

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()

        if tasks:
            print_tasks()

            try:
                task_id = int(input("Choose task by ID (0. Back to Main Menu): "))
            except ValueError:
                print("Please enter a valid ID!")
                conn.close()
                return

            if task_id == 0:
                conn.close()
                return
            else:
                cursor.execute(
                    "SELECT * FROM tasks WHERE id = ?",
                    (task_id,)
                )

                task = cursor.fetchone()

                if task:
                    cursor.execute(
                        "DELETE FROM tasks WHERE id = ?",
                        (task_id,)
                    )

                    conn.commit()
                    print("Task is deleted!")
                else:
                    print("Task not found")

                print_tasks()
        else:
            print("There is no task")
            return

        conn.close()

# 4 task
def edit_task():

    print("\n╭──────────────────────────────╮")
    print("│          EDIT TASK           │")
    print("╰──────────────────────────────╯")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    if tasks:
        print_tasks()

        try:
            task_id = int(input("Choose task by ID: "))
        except ValueError:
            print("Please enter a valid ID!")
            conn.close()
            return

        cursor.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        )

        task = cursor.fetchone()

        if task:
            task_title = input("Type new title for task: ")

            if task_title:
                cursor.execute(
                    "UPDATE tasks SET task = ? WHERE id = ?",
                    (task_title, task_id)
                )

                conn.commit()
                print("Task edited!")
            else:
                print("Task name cannot be empty!")
        else:
            print("Task not found!")

    else:
        print("There is no task")

    conn.close()

# 5 task
def complete_task():

    print("\n╭──────────────────────────────╮")
    print("│        COMPLETE TASK         │")
    print("╰──────────────────────────────╯")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    if tasks:
        print_tasks()

        try:
            task_id = int(input("Choose task by ID: "))
        except ValueError:
            print("Please enter a valid ID!")
            conn.close()
            return

        cursor.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        )

        task = cursor.fetchone()

        if task:
            if task[2] == completed:
                print("Task is already completed.")

                answer = input(
                    "Do you want to return it to In Progress? (y/n): "
                )

                if answer.lower() == "y":
                    cursor.execute(
                        "UPDATE tasks SET status = ? WHERE id = ?",
                        (in_progress, task_id)
                    )

                    print("Task returned to In Progress!")

                elif answer.lower() == "n":
                    print("Task status was not changed.")

                else:
                    print("Invalid choice!")

            else:
                cursor.execute(
                    "UPDATE tasks SET status = ? WHERE id = ?",
                    (completed, task_id)
                )

                print("Task completed!")

            conn.commit()

        else:
            print("Task not found!")

        print_tasks()

    else:
        print("There is no task")

    conn.close()

# 6 task
def show_statistics():

    print("\n╭──────────────────────────────╮")
    print("│          STATISTICS          │")
    print("╰──────────────────────────────╯")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    tasks_count = cursor.fetchone()[0]

    if tasks_count > 0:
        cursor.execute(
            "SELECT COUNT(*) FROM tasks WHERE status = ?",
            (completed,)
        )

        done_tasks = cursor.fetchone()[0]

        not_done_tasks = tasks_count - done_tasks

        print(f"Tasks count: {tasks_count}")
        print(f"Done tasks count: {done_tasks}")
        print(f"Not done tasks count: {not_done_tasks}")

    else:
        print("There is no task")

    conn.close()