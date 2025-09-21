from src.data_loader import DataLoader
from src.db_manager import DBManager
from src.menu import MenuManager
from src.utils import setup_logging


def main():
    """Основная функция программы"""
    print("=== Парсер вакансий с hh.ru ===")

    # Настройка логирования
    setup_logging()

    try:
        # Загрузка данных
        data_loader = DataLoader()
        data_loader.load_and_save_data()

        # Работа с меню
        db_manager = DBManager()
        menu_manager = MenuManager(db_manager)

        # Главный цикл меню
        running = True
        while running:
            menu_manager.display_menu()
            choice = input("Выберите действие: ").strip()
            running = menu_manager.handle_choice(choice)

    except Exception as e:
        print(f"Произошла ошибка: {e}")

    finally:
        # Закрытие соединений
        if 'db_manager' in locals():
            db_manager.close()
        print("Программа завершена.")


if __name__ == "__main__":
    main()
