import logging
from typing import Any, Dict, List


def setup_logging() -> None:
    """Настройка логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('app.log'),
            logging.StreamHandler()
        ]
    )


def display_vacancies(vacancies: List[Dict[str, Any]], title: str = "Вакансии") -> None:
    """Отображение списка вакансий в читаемом формате"""
    print(f"\n{title}:")
    if not vacancies:
        print("Нет данных для отображения")
        return

    for vac in vacancies:
        print(f"{vac['company']} - {vac['vacancy']}")
        print(f"Зарплата: {vac['salary']}")
        print(f"Ссылка: {vac['url']}")
        print("-" * 40)


def display_companies(companies: List[Dict[str, Any]], title: str = "Компании") -> None:
    """Отображение списка компаний"""
    print(f"\n{title}:")
    if not companies:
        print("Нет данных для отображения")
        return

    for company in companies:
        print(f"{company['company']}: {company['vacancies_count']} вакансий")
