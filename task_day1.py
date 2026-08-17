tasks = []


def add_task():
    task = input("Enter your task: ")
    tasks.append({
        "task": task,
        "completed": False
    })
    print("Task added successfully!")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\nYour Tasks:")

    for index, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "✅ Completed"
        else:
            status = "❌ Pending"

        print(f"{index}. {task['task']} - {status}")


def complete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    task_number = int(input("Enter the task number to complete: "))

    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number.")


while True:

    print("\n==============================")
    print("       DAILY TASK TRACKER")
    print("==============================")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        print("Goodbye! Have a productive day 🚀")
        break

    else:
        print("Invalid choice. Please try again.")