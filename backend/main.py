from backend.database import (
    initialize_database,
    add_task,
    get_all_tasks,
    update_task_status,
    delete_task
)


# Get valid integer input
def get_valid_integer(message):

    while True:

        try:
            number = int(input(message))

            if number <= 0:
                print("Enter a positive integer.")
                continue

            return number

        except ValueError:
            print("Invalid input. Please enter an integer.")


# Add a new task
def add_new_task():

    description = input("Enter task description: ").strip()

    if not description:
        print("Task description cannot be empty.")
        return

    print("\nChoose priority:")
    print("1. Critical")
    print("2. High")
    print("3. Medium")
    print("4. Low")

    priority_options = {
        "1": "Critical",
        "2": "High",
        "3": "Medium",
        "4": "Low"
    }

    choice = input("Enter priority: ").strip()

    priority = priority_options.get(choice)

    if priority is None:
        print("Invalid priority. Defaulting to Medium.")
        priority = "Medium"

    try:
        task_id = add_task(description, priority)

        print(f"\nTask added successfully!")
        print(f"Task ID: {task_id}")

    except ValueError as error:
        print(f"Error: {error}")


# Display all tasks
def display_tasks():

    tasks = get_all_tasks()

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n========== AGENTBENCH TASKS ==========")

    for task in tasks:

        task_id, description, priority, status, created_at = task

        print(f"\nID: {task_id}")
        print(f"Description: {description}")
        print(f"Priority: {priority}")
        print(f"Status: {status}")
        print(f"Created At: {created_at}")

        print("--------------------------------------")


# Complete a task
def complete_task():

    task_id = get_valid_integer("Enter task ID: ")

    try:
        updated = update_task_status(task_id, "Completed")

        if updated:
            print("Task marked as completed.")

        else:
            print("Task ID not found.")

    except ValueError as error:
        print(f"Error: {error}")


# Delete a task
def remove_task():

    task_id = get_valid_integer("Enter task ID: ")

    deleted = delete_task(task_id)

    if deleted:
        print("Task deleted successfully.")

    else:
        print("Task ID not found.")


# Main application
def main():

    initialize_database()

    while True:

        print("\n========== AGENTBENCH ==========")

        print("1. Add Task")
        print("2. Display Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_new_task()

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            remove_task()

        elif choice == "5":
            print("Exiting AgentBench.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()