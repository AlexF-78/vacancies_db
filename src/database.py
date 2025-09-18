from typing import Any, Dict

import psycopg2
from psycopg2 import sql

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER


class DatabaseManager:
    """Класс для управления базой данных PostgreSQL"""

    def __init__(self):
        self.connection = None
        self.cursor = None
        self.is_connected = False  # Флаг для отслеживания состояния подключения

    def connect(self, database: str = "postgres", show_message: bool = True) -> None:
        """Подключение к базе данных"""
        try:
            self.connection = psycopg2.connect(
                database=database,
                user=DB_USER,
                password=DB_PASSWORD,
                host=DB_HOST,
                port=DB_PORT
            )
            self.connection.autocommit = True
            self.cursor = self.connection.cursor()
            self.is_connected = True

            # Выводим сообщение только если явно указано
            if show_message:
                # print("Успешное подключение к базе данных")
                pass

        except Exception:
            # print(f"Ошибка подключения к базе данных: {e}")
            self.is_connected = False
            raise

    def create_database(self) -> None:
        """Создание базы данных"""
        try:
            # Подключаемся к базе postgres для создания новой БД
            self.connect("postgres", show_message=False)  # Не показываем сообщение

            # Проверяем существование базы данных
            self.cursor.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,)
            )
            exists = self.cursor.fetchone()

            if not exists:
                self.cursor.execute(sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier(DB_NAME))
                )
                # print(f"База данных {DB_NAME} создана успешно")
            else:
                # print(f"База данных {DB_NAME} уже существует")
                pass

            self.close()

        except Exception:
            # print(f"Ошибка при создании базы данных: {e}")
            raise

    def create_tables(self) -> None:
        """Создание таблиц в базе данных"""
        try:
            self.connect(DB_NAME, show_message=False)  # Не показываем сообщение

            # Создание таблицы employers
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS employers (
                    id INTEGER PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    area VARCHAR(100),
                    site_url VARCHAR(255),
                    alternate_url VARCHAR(255),
                    open_vacancies INTEGER
                )
            """)

            # Создание таблицы vacancies
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS vacancies (
                    id INTEGER PRIMARY KEY,
                    employer_id INTEGER REFERENCES employers(id) ON DELETE CASCADE,
                    name VARCHAR(255) NOT NULL,
                    salary_from INTEGER,
                    salary_to INTEGER,
                    currency VARCHAR(10),
                    area VARCHAR(100),
                    experience VARCHAR(100),
                    employment VARCHAR(100),
                    schedule VARCHAR(100),
                    published_at TIMESTAMP,
                    created_at TIMESTAMP,
                    archived BOOLEAN,
                    alternate_url VARCHAR(255),
                    snippet TEXT
                )
            """)

            # print("Таблицы созданы успешно")
            self.close()

        except Exception:
            # print(f"Ошибка при создании таблиц: {e}")
            raise

    def insert_employer_data(self, employer_data: Dict[str, Any]) -> None:
        """Вставка данных работодателя"""
        try:
            # Подключаемся только если еще не подключены
            if not self.is_connected:
                self.connect(DB_NAME, show_message=False)

            query = """
                INSERT INTO employers (id, name, description, area, site_url, alternate_url, open_vacancies)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    name = EXCLUDED.name,
                    description = EXCLUDED.description,
                    area = EXCLUDED.area,
                    site_url = EXCLUDED.site_url,
                    alternate_url = EXCLUDED.alternate_url,
                    open_vacancies = EXCLUDED.open_vacancies
            """

            self.cursor.execute(query, (
                employer_data['id'],
                employer_data['name'],
                employer_data.get('description'),
                employer_data['area'].get('name') if employer_data.get('area') else None,
                employer_data.get('site_url'),
                employer_data.get('alternate_url'),
                employer_data.get('open_vacancies', 0)
            ))

            self.connection.commit()

        except Exception:
            # print(f"Ошибка при вставке данных работодателя: {e}")
            self.connection.rollback()
            raise

    def insert_vacancy_data(self, vacancy_data: Dict[str, Any]) -> None:
        """Вставка данных вакансии"""
        try:
            # Подключаемся только если еще не подключены
            if not self.is_connected:
                self.connect(DB_NAME, show_message=False)

            query = """
                INSERT INTO vacancies (id, employer_id, name, salary_from, salary_to, currency, area,
                                     experience, employment, schedule, published_at, created_at,
                                     archived, alternate_url, snippet)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO UPDATE SET
                    name = EXCLUDED.name,
                    salary_from = EXCLUDED.salary_from,
                    salary_to = EXCLUDED.salary_to,
                    currency = EXCLUDED.currency,
                    area = EXCLUDED.area,
                    experience = EXCLUDED.experience,
                    employment = EXCLUDED.employment,
                    schedule = EXCLUDED.schedule,
                    published_at = EXCLUDED.published_at,
                    created_at = EXCLUDED.created_at,
                    archived = EXCLUDED.archived,
                    alternate_url = EXCLUDED.alternate_url,
                    snippet = EXCLUDED.snippet
            """

            salary = vacancy_data.get('salary')
            if salary:
                salary_from = salary.get('from')
                salary_to = salary.get('to')
                currency = salary.get('currency')
            else:
                salary_from = salary_to = currency = None

            self.cursor.execute(query, (
                vacancy_data['id'],
                vacancy_data['employer']['id'],
                vacancy_data['name'],
                salary_from,
                salary_to,
                currency,
                vacancy_data['area'].get('name') if vacancy_data.get('area') else None,
                vacancy_data['experience'].get('name') if vacancy_data.get('experience') else None,
                vacancy_data['employment'].get('name') if vacancy_data.get('employment') else None,
                vacancy_data['schedule'].get('name') if vacancy_data.get('schedule') else None,
                vacancy_data.get('published_at'),
                vacancy_data.get('created_at'),
                vacancy_data.get('archived', False),
                vacancy_data.get('alternate_url'),
                vacancy_data['snippet'].get('requirement') if vacancy_data.get('snippet') else None
            ))

            self.connection.commit()

        except Exception:
            # print(f"Ошибка при вставке данных вакансии: {e}")
            self.connection.rollback()
            raise

    def close(self) -> None:
        """Закрытие соединения с базой данных"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        self.is_connected = False  # Сбрасываем флаг при закрытии
