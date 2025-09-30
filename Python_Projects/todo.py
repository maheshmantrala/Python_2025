import os
TASK_FILE = 'tasks.txt'
def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open (TASK_FILE,'r') as file:
        tasks=[line.strip() for line in file.readlines()]
    return tasks

def save_tasks(tasks):
    with open(TASK_FILE,'w') as file:
        for t in tasks:
            file.write(t+'\n')

def view_tasks(tasks):
    if not tasks:
        print("no tasks found.")
        return
    print("\nyour tasks:")
    for i,task in enumerate(tasks,start=1):
        print(f"{i}. {task}")

def add_task(tasks):
    task=input("Enter a new task: ")
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added: {task}")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    index=int(input("Enter the task number to delete: "))
    if  1<=index<=len(tasks):
        removed=tasks.pop(index-1)
        save_tasks(tasks)
        print(f"❌ Task deleted: {removed}")
    else:
        print("Invalid task Number")

def main():
    tasks=load_tasks()
    while True:
        print("\n-----TO-DO List Menu")
        print("1.View tasks")
        print("2.Add A New Task")
        print("3.Delete A Task")
        print("4.Exit")

        choice=input("Enter Your Choice")
        if choice=='1':
            view_tasks(tasks)
        elif choice=='2':
            add_task(tasks)
        elif choice=='3':
            delete_task(tasks)
        elif choice=='4':   
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__=="__main__":
    main()  
