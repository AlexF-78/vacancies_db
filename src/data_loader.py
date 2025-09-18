from typing import Any, Dict

from config import COMPANIES
from src.api import HHAPI
from src.database import DatabaseManager


class DataLoader:
    """Класс для загрузки и сохранения данных"""

    def __init__(self):
        self.api = HHAPI()
        self.db_manager = DatabaseManager()

    def load_and_save_data(self) -> None:
        """Загрузка и сохранение всех данных"""
        # print("Создание базы данных...")
        self.db_manager.create_database()

        # print("Создание таблиц...")
        self.db_manager.create_tables()

        # print("Получение данных с hh.ru...")
        company_ids = [company["id"] for company in COMPANIES]
        employers_data = self.api.get_all_employers_data(company_ids)

        # print("Заполнение базы данных...")
        self._save_employers_data(employers_data)

        # print("Данные успешно сохранены в базу данных!")

    def _save_employers_data(self, employers_data: Dict[int, Dict[str, Any]]) -> None:
        """Сохранение данных работодателей и вакансий"""
        for company_id, data in employers_data.items():
            # Сохранение данных работодателя
            self.db_manager.insert_employer_data(data['employer'])

            # Сохранение вакансий работодателя
            for vacancy in data['vacancies']:
                self.db_manager.insert_vacancy_data(vacancy)
