from src.db_manager import DBManager
from src.utils import display_companies, display_vacancies


class MenuManager:
    """Класс для управления меню интерфейса"""

    def __init__(self, db_manager: DBManager):
        self.db_manager = db_manager
        self.menu_options = {
            "1": {"name": "Список компаний и количество вакансий", "handler": self._show_companies},
            "2": {"name": "Список всех вакансий", "handler": self._show_all_vacancies},
            "3": {"name": "Средняя зарплата по вакансиям", "handler": self._show_avg_salary},
            "4": {"name": "Вакансии с зарплатой выше средней", "handler": self._show_high_salary_vacancies},
            "5": {"name": "Поиск вакансий по ключевому слову", "handler": self._search_vacancies},
            "0": {"name": "Выход", "handler": self._exit}
        }

    def display_menu(self) -> None:
        """Отображение меню"""
        print("\n" + "=" * 50)
        print("Меню работы с базой данных вакансий:")
        for key, option in self.menu_options.items():
            print(f"{key}. {option['name']}")

    def handle_choice(self, choice: str) -> bool:
        """Обработка выбора пользователя"""
        if not choice.strip():  # Проверяет на пустую строку
            print("Не верный выбор! Попробуйте снова.")
            return True

        option = self.menu_options.get(choice)
        if option:
            return option["handler"]()
        else:
            print("Неверный выбор! Попробуйте снова.")
            return True

    def _show_companies(self) -> bool:
        """Показать компании и количество вакансий"""
        companies = self.db_manager.get_companies_and_vacancies_count()
        display_companies(companies)
        return True

    def _show_all_vacancies(self) -> bool:
        """Показать все вакансии"""
        vacancies = self.db_manager.get_all_vacancies()
        display_vacancies(vacancies, "Все вакансии")
        return True

    def _show_avg_salary(self) -> bool:
        """Показать среднюю зарплату"""
        avg_salary = self.db_manager.get_avg_salary()
        print(f"\nСредняя зарплата по вакансиям: {avg_salary} руб.")
        return True

    def _show_high_salary_vacancies(self) -> bool:
        """Показать вакансии с высокой зарплатой"""
        vacancies = self.db_manager.get_vacancies_with_higher_salary()
        display_vacancies(vacancies, "Вакансии с зарплатой выше средней")
        return True

    def _search_vacancies(self) -> bool:
        """Поиск вакансий по ключевому слову"""
        keyword = input("Введите ключевое слово для поиска: ").strip()
        if keyword:
            vacancies = self.db_manager.get_vacancies_with_keyword(keyword)
            display_vacancies(vacancies, f"Результаты поиска по '{keyword}'")
        else:
            print("Ключевое слово не может быть пустым!")
        return True

    def _exit(self) -> bool:
        """Выход из программы"""
        print("Выход из программы...")
        return False
