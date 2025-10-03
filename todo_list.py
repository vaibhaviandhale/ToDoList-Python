import csv
import os

FILENAME = "tasks.csv"

# Ensure the file exists
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Task", "Status"])  # Header


def add_task(task):
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([task, "Pending"])
    print(f"✅ Task added: {task}")


def view_tasks():
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        tasks = list(reader)[1:]  # skip header
        if not tasks:
            print("📂 No tasks found.")
            return
        print("\n📋 To-Do List:")
        for i, (task, status) in enumerate(tasks, start=1):
            print(f"{i}. {task} - {status}")


def mark_done(task_number):
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if task_number < 1 or task_number >= len(rows):
        print("❌ Invalid task number.")
        return

    rows[task_number][1] = "Done ✅"

    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print(f"✔ Task {task_number} marked as Done.")


def delete_task(task_number):
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if task_number < 1 or task_number >= len(rows):
        print("❌ Invalid task number.")
        return

    removed_task = rows.pop(task_number)

    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print(f"🗑 Deleted task: {removed_task[0]}")


def main():
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter task: ")
            add_task(task)
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            try:
                task_num = int(input("Enter task number to mark as done: "))
                mark_done(task_num)
            except ValueError:
                print("❌ Please enter a valid number.")
        elif choice == "4":
            view_tasks()
            try:
                task_num = int(input("Enter task number to delete: "))
                delete_task(task_num)
            except ValueError:
                print("❌ Please enter a valid number.")
        elif choice == "5":
            print("👋 Exiting To-Do List. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
