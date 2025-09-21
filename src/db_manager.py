from typing import Any, Dict, List

import psycopg2

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER


class DBManager:
    """Класс для работы с данными в базе данных"""

    def __init__(self):
        self.connection = psycopg2.connect(
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
        )
        self.connection.autocommit = True

    def get_companies_and_vacancies_count(self) -> List[Dict[str, Any]]:
        """
        Получает список всех компаний и количество вакансий у каждой компании

        Returns:
            List[Dict]: Список словарей с информацией о компаниях и количестве вакансий
        """
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT e.name, COUNT(v.id) as vacancies_count
                    FROM employers e
                    LEFT JOIN vacancies v ON e.id = v.employer_id
                    GROUP BY e.id, e.name
                    ORDER BY vacancies_count DESC
                """
                )

                result = []
                for row in cursor.fetchall():
                    result.append({"company": row[0], "vacancies_count": row[1]})

                return result

        except Exception:
            # print(f"Ошибка при получении данных: {e}")
            return []

    def get_all_vacancies(self) -> List[Dict[str, Any]]:
        """
        Получает список всех вакансий с указанием названия компании,
        названия вакансии, зарплаты и ссылки на вакансию

        Returns:
            List[Dict]: Список словарей с информацией о вакансиях
        """
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT
                        e.name as company_name,
                        v.name as vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.currency,
                        v.alternate_url
                    FROM vacancies v
                    JOIN employers e ON v.employer_id = e.id
                    ORDER BY e.name, v.name
                """
                )

                result = []
                for row in cursor.fetchall():
                    salary_info = ""
                    if row[2] or row[3]:
                        salary_info = f"{row[2] or ''}-{row[3] or ''} {row[4] or ''}"
                    else:
                        salary_info = "Не указана"

                    result.append(
                        {
                            "company": row[0],
                            "vacancy": row[1],
                            "salary": salary_info,
                            "url": row[5],
                        }
                    )

                return result

        except Exception:
            # print(f"Ошибка при получении данных: {e}")
            return []

    def get_avg_salary(self) -> float:
        """
        Получает среднюю зарплату по вакансиям

        Returns:
            float: Средняя зарплата
        """
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT AVG(
                        CASE
                            WHEN salary_from IS NOT NULL AND salary_to IS NOT NULL THEN (salary_from + salary_to)/2
                            WHEN salary_from IS NOT NULL THEN salary_from
                            WHEN salary_to IS NOT NULL THEN salary_to
                        ELSE NULL
                    END
                    )
                    FROM vacancies
                """
                )

                result = cursor.fetchone()[0]
                return round(float(result), 2) if result else 0.0

        except Exception:
            # print(f"Ошибка при получении данных: {e}")
            return 0.0

    def get_vacancies_with_higher_salary(self) -> List[Dict[str, Any]]:
        """
        Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям

        Returns:
            List[Dict]: Список вакансий с зарплатой выше средней
        """
        try:
            avg_salary = self.get_avg_salary()

            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT
                        e.name as company_name,
                        v.name as vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.currency,
                        v.alternate_url
                    FROM vacancies v
                    JOIN employers e ON v.employer_id = e.id
                    WHERE (
                        CASE
                            WHEN v.salary_from IS NOT NULL AND v.salary_to IS NOT NULL
                            THEN (v.salary_from + v.salary_to) / 2
                            WHEN v.salary_from IS NOT NULL THEN v.salary_from
                            WHEN v.salary_to IS NOT NULL THEN v.salary_to
                            ELSE NULL
                        END
                    ) > %s
                    ORDER BY (
                    CASE
                        WHEN v.salary_from IS NOT NULL AND v.salary_to IS NOT NULL
                        THEN (v.salary_from + v.salary_to) / 2
                        WHEN v.salary_from IS NOT NULL THEN v.salary_from
                        WHEN v.salary_to IS NOT NULL THEN v.salary_to
                        ELSE NULL
                    END
                ) DESC
                """,
                    (avg_salary,),
                )

                result = []
                for row in cursor.fetchall():
                    salary_info = f"{row[2] or ''}-{row[3] or ''} {row[4] or ''}"

                    result.append(
                        {
                            "company": row[0],
                            "vacancy": row[1],
                            "salary": salary_info,
                            "url": row[5],
                        }
                    )

                return result

        except Exception:
            # print(f"Ошибка при получении данных: {e}")
            return []

    def get_vacancies_with_keyword(self, keyword: str) -> List[Dict[str, Any]]:
        """
        Получает список всех вакансий, в названии которых содержатся переданные слова

        Args:
            keyword (str): Ключевое слово для поиска

        Returns:
            List[Dict]: Список вакансий, содержащих ключевое слово в названии
        """
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT
                        e.name as company_name,
                        v.name as vacancy_name,
                        v.salary_from,
                        v.salary_to,
                        v.currency,
                        v.alternate_url
                    FROM vacancies v
                    JOIN employers e ON v.employer_id = e.id
                    WHERE LOWER(v.name) LIKE %s
                    ORDER BY e.name, v.name
                """,
                    (f"%{keyword.lower()}%",),
                )

                result = []
                for row in cursor.fetchall():
                    salary_info = ""
                    if row[2] or row[3]:
                        salary_info = f"{row[2] or ''}-{row[3] or ''} {row[4] or ''}"
                    else:
                        salary_info = "Не указана"

                    result.append(
                        {
                            "company": row[0],
                            "vacancy": row[1],
                            "salary": salary_info,
                            "url": row[5],
                        }
                    )

                return result

        except Exception:
            # print(f"Ошибка при получении данных: {e}")
            return []

    def close(self) -> None:
        """Закрытие соединения с базой данных"""
        if self.connection:
            self.connection.close()
