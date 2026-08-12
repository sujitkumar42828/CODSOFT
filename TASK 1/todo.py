tasks = []

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added successfully")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available")
    else:
        print("\nYour Tasks")
        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])

def delete_task():

    if len(tasks) == 0:
        print("No tasks available")
        return
    

    view_tasks()

    number = int(input("Enter task number to delete: "))
    if number >= 1 and number <= len(tasks):
        tasks.pop(number - 1)
        print("Task deleted successfully")
    else:
        print("Invalid task number")

print("================================")
print("   SUJIT'S TO DO LIST MANAGER")
print("================================")

while True:

    print("\n=== TO DO LIST ===")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")