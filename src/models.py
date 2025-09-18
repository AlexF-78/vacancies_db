from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Employer:
    """Модель работодателя"""
    id: int
    name: str
    description: Optional[str] = None
    area: Optional[str] = None
    site_url: Optional[str] = None
    alternate_url: Optional[str] = None
    open_vacancies: int = 0


@dataclass
class Vacancy:
    """Модель вакансии"""
    id: int
    employer_id: int
    name: str
    salary_from: Optional[int] = None
    salary_to: Optional[int] = None
    currency: Optional[str] = None
    area: Optional[str] = None
    experience: Optional[str] = None
    employment: Optional[str] = None
    schedule: Optional[str] = None
    published_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    archived: bool = False
    alternate_url: Optional[str] = None
    snippet: Optional[str] = None
