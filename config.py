import os
from dotenv import load_dotenv

load_dotenv()

DB_NAME = "hh_vacancies"
DB_USER = "postgres"
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = "localhost"
DB_PORT = "5432"

# Список компаний для сбора данных
COMPANIES = [
    {"id": 1740, "name": "Яндекс"},
    {"id": 3529, "name": "Сбер"},
    {"id": 2748, "name": "Ростелеком"},
    {"id": 41862, "name": "Тинькофф"},
    {"id": 3776, "name": "МТС"},
    {"id": 39305, "name": "Газпром нефть"},
    {"id": 907345, "name": "Ozon"},
    {"id": 1057, "name": "Касперский"},
    {"id": 49357, "name": "Билайн"},
    {"id": 64174, "name": "2ГИС"}
]

# Настройки API
HH_API_URL = "https://api.hh.ru/"
