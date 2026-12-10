import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    """Read tasks from the file. Return an empty list if there is no file yet."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Write the tasks to the file so they are not lost."""
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour tasks:")
    for i, task in enumerate(tasks, start=1):
        due = task.get("due_date") or "no date"
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']} (Due: {due})")


def add_task(tasks):
    title = input("Enter task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return

    due_date = input("Due date (YYYY-MM-DD, or press Enter to skip): ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Task not added.")
            return

    tasks.append({"title": title, "done": False, "due_date": due_date})
    save_tasks(tasks)
    print("Task added.")
    

def ask_task_number(tasks, prompt):
    """Ask for a task number and return its list position, or None if invalid."""
    try:
        number = int(input(prompt))
        if 1 <= number <= len(tasks):
            return number - 1
    except ValueError:
        pass
    print("Invalid task number.")
    return None


def complete_task(tasks):
    show_tasks(tasks)
    index = ask_task_number(tasks, "Task number to mark as done: ")
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print("Task marked as done.")


def delete_task(tasks):
    show_tasks(tasks)
    index = ask_task_number(tasks, "Task number to delete: ")
    if index is not None:
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted: {removed['title']}")


def clear_completed(tasks):
    tasks[:] = [t for t in tasks if not t["done"]]
    save_tasks(tasks)
    print("Completed tasks cleared.")


def edit_task(tasks):
    show_tasks(tasks)
    index = ask_task_number(tasks, "Task number to edit: ")
    if index is not None:
        new_title = input("New title: ").strip()
        if new_title:
            tasks[index]["title"] = new_title
            save_tasks(tasks)
            print("Task updated.")
        else:
            print("Title cannot be empty.")


def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO APP =====")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Clear completed tasks")
        print("6. Edit task")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            clear_completed(tasks)
        elif choice == "6":
            edit_task(tasks)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 7.")


main()