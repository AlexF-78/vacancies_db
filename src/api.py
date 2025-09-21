import logging
import time
from typing import Any, Dict, List

import requests

from config import HH_API_URL

logger = logging.getLogger(__name__)


class HHAPI:
    """Класс для работы с API HH"""

    def __init__(self):
        self.base_url = HH_API_URL
        self.headers = {"User-Agent": "HH-User-Agent"}

    def get_employer_info(self, employer_id: int) -> Dict[str, Any]:
        """Получение информации о работодателе по ID"""
        url = f"{self.base_url}employers/{employer_id}"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_employer_vacancies(self, employer_id: int) -> List[Dict[str, Any]]:
        """Получение вакансий работодателя по ID"""
        url = f"{self.base_url}vacancies"
        params = {
            "employer_id": employer_id,
            "per_page": 100,  # Максимальное количество на странице
            "page": 0,
        }

        vacancies = []
        try:
            while True:
                params["page"] += 1
                response = requests.get(url, params=params, headers=self.headers)

                # Обработка ошибки 400
                if response.status_code == 400:
                    break
                response.raise_for_status()
                data = response.json()

                vacancies.extend(data["items"])

                # Проверяем, есть ли следующая страница
                if params["page"] >= data["pages"]:
                    break

                # Задержка для соблюдения лимитов API
                time.sleep(0.1)
        except Exception as e:
            logger.debug(f"Ошибка при получении вакансий компании {employer_id} : {e}")

        return vacancies

    def get_all_employers_data(
        self, company_ids: List[int]
    ) -> Dict[str, List[Dict[str, Any]]]:
        """Получение данных всех компаний и их вакансий"""
        employers_data = {}

        for company_id in company_ids:
            try:
                # print(f"Получение данных для компании ID: {company_id}")
                employer_info = self.get_employer_info(company_id)
                vacancies = self.get_employer_vacancies(company_id)

                employers_data[company_id] = {
                    "employer": employer_info,
                    "vacancies": vacancies,
                }

                # print(f"Получено {len(vacancies)} вакансий для {employer_info['name']}")

            except Exception:
                # print(f"Ошибка при получении данных для компании {company_id}: {e}")
                pass
            # Задержка между запросами
            time.sleep(0.5)

        return employers_data
