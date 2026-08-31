# ---------- TO-DO LIST APPLICATION ----------

tasks = []  # This list will store all tasks (each task is a dictionary)


def add_task():
    description = input("Enter task description: ")
    task = {"description": description, "completed": False}
    tasks.append(task)
    print("Task added successfully!\n")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet!\n")
        return

    print("\n--- YOUR TASKS ---")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Not Done"
        print(f"{index}. {task['description']} [{status}]")
    print()


def mark_completed():
    view_tasks()
    if len(tasks) == 0:
        return

    try:
        task_num = int(input("Enter task number to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print("Task marked as completed!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    while True:
        print("===== TO-DO LIST MENU =====")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. View Tasks")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            mark_completed()
        elif choice == "3":
            view_tasks()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


main()