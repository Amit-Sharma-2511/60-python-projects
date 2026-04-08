def main():
    todo_list = []
    while True:
        print("\n--- To-Do List ---")
        for i, item in enumerate(todo_list, 1):
            print(f"{i}. {item}")
        print("\nOptions: [1] Add  [2] Remove  [3] Quit")
        choice = input("Choose an option: ")
        
        if choice == '1':
            task = input("Enter task: ")
            todo_list.append(task)
        elif choice == '2':
            try:
                task_num = int(input("Enter task number to remove: "))
                if 1 <= task_num <= len(todo_list):
                    todo_list.pop(task_num - 1)
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a number.")
        elif choice == '3':
            break

if __name__ == "__main__":
    main()
