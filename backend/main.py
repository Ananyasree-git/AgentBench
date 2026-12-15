tasks=[]
def addtask(tasks):
    description=input("Enter the task description: ")
    expected_result=input("Enter the expected result: ")
    task={"task_id":len(tasks)+1,"description":description,"expected_result":expected_result,"status":"pending"}
    tasks.append(task)
    print("Task added successfully!")
def display_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for task in tasks:
            print(f"Task ID: {task['task_id']}, Description: {task['description']}, Expected Result: {task['expected_result']}, Status: {task['status']}")
def update_task(tasks):
    task_id=int(input("Enter the task ID to update: "))
    for task in tasks:
        if task["task_id"]==task_id:
            task["status"]="completed"
            print("Task updated successfully!")
            return
    print("Task not found.")
def delete_task(tasks):
    task_id=int(input("Enter the task ID to delete: "))
    for task in tasks:
        if task["task_id"]==task_id:
            tasks.remove(task)
            print("Task deleted successfully!")
            return
    print("Task not found.")
def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Display Tasks")
        print("3. Update Task")
        print("4. Exit")
        print("5. Delete Task")
        choice=input("Enter your choice: ")
        if choice=="1":
            addtask(tasks)
        elif choice=="2":
            display_tasks(tasks)
        elif choice=="3":
            update_task(tasks)
        elif choice=="4":
            print("Exiting the program.")
            break
        elif choice=="5":
            delete_task(tasks)
        else:
            print("Invalid choice. Please try again.")
if __name__=="__main__":
    main()