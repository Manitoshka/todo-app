from logic import TaskManager

class ConsoleUI:
    def __init__(self, manager: TaskManager):
        self.manager = manager

    def show_menu(self):
        print("\n--- Меню ---")
        print("1. Показать все дела")
        print("2. Добавить дело")
        print("3. Отметить выполненным")
        print("4. Удалить дело")
        print("5. Показать невыполненные")
        print("0. Выход")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Выберите пункт: ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                tasks = self.manager.get_all()
                if not tasks:
                    print("Список пуст.")
                for t in tasks:
                    print(t)
            elif choice == "2":
                title = input("Название: ")
                deadline = input("Срок (ГГГГ-ММ-ДД): ")
                try:
                    self.manager.add_task(title, deadline)
                    print("Дело добавлено!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
            elif choice == "3":
                title = input("Название выполненного дела: ")
                try:
                    self.manager.mark_done(title)
                    print("Отмечено!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
            elif choice == "4":
                title = input("Название для удаления: ")
                try:
                    self.manager.remove_task(title)
                    print("Удалено!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
            elif choice == "5":
                tasks = self.manager.get_pending()
                if not tasks:
                    print("Нет невыполненных дел.")
                for t in tasks:
                    print(t)
            else:
                print("Неверный пункт меню.")