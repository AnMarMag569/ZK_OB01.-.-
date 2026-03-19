class Task:
    def __init__(self, opis, time):
        self.opis = opis
        self.time = time
        self.end = False

    def mark_end(self):
        self.end = True


class TaskManager:
    def __init__(self):
        self.tasks = []

    # Добавление задачи
    def add_task(self, opis, time):
        task = Task(opis, time)
        self.tasks.append(task)

    # Отметка выполненной задачи
    def end_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_end()

    # Вывод текущих задач (не выполненных)
    def show_current_tasks(self):
        print("\n !!! Текущие задачи:\n")
        has_tasks = False

        for i, task in enumerate(self.tasks):
            if not task.end:
                print(f"{i+1}. {task.opis} (до {task.time})")
                has_tasks = True

        if not has_tasks:
            print(" !!! Урряяя )) Нет текущих задач ))")


manager = TaskManager()

manager.add_task("Поругаться с мужем", "20.03")
manager.add_task("Купить новую кофточку", "21.03")
manager.add_task("Купить дом в Калифорнии", "22.03")

manager.show_current_tasks()

# Отмечаем первую задачу выполненной
manager.end_task(0)

manager.show_current_tasks()