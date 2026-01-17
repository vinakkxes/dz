def add_task(task_list, task):
    task_list.append(task)

def remove_task(task_list, task_index):
    if 0 <= task_index < len(task_list):
        task_list.pop(task_index)

def mark_completed(task_list, task_index):
    if 0 <= task_index < len(task_list):
        if not task_list[task_index].startswith("[✓] "):
            task_list[task_index] = f"[✓] {task_list[task_index]}"

def show_tasks(task_list):
    if not task_list:
        print("Список задач пуст.")
    for i, task in enumerate(task_list, 1):
        print(f"{i}. {task}")

def find_tasks(task_list, keyword):
    found = [task for task in task_list if keyword.lower() in task.lower()]
    return found

def todo_manager():
    tasks = []
    
    while True:
        print("\n=== Меню задач ===")
        print("1. Добавить задачу")
        print("2. Удалить задачу")
        print("3. Отметить выполненной")
        print("4. Показать все задачи")
        print("5. Найти задачу")
        print("6. Выйти")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            task = input("Введите задачу: ")
            add_task(tasks, task)
        elif choice == "2":
            show_tasks(tasks)
            try:
                index = int(input("Номер задачи для удаления: ")) - 1
                remove_task(tasks, index)
            except ValueError:
                print("Неверный номер.")
        elif choice == "3":
            show_tasks(tasks)
            try:
                index = int(input("Номер выполненной задачи: ")) - 1
                mark_completed(tasks, index)
            except ValueError:
                print("Неверный номер.")
        elif choice == "4":
            show_tasks(tasks)
        elif choice == "5":
            keyword = input("Введите ключевое слово: ")
            found = find_tasks(tasks, keyword)
            if found:
                print("Найденные задачи:")
                for task in found:
                    print(f"- {task}")
            else:
                print("Задачи не найдены.")
        elif choice == "6":
            break
        else:
            print("Неверный выбор.")

# Пример использования
todo_manager()
