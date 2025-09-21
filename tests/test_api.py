from unittest.mock import Mock, patch

import pytest
import requests

from src.api import HHAPI


class TestHHAPI:
    """Тесты для класса HHAPI"""

    def test_init(self):
        """Тест инициализации класса"""
        api = HHAPI()
        assert hasattr(api, 'base_url')
        assert hasattr(api, 'headers')
        assert api.headers == {'User-Agent': 'HH-User-Agent'}

    @patch('src.api.requests.get')  # Исправленный путь
    def test_get_employer_info_success(self, mock_get):
        """Тест успешного получения информации о работодателе"""
        # Мокируем ответ API
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'id': 123,
            'name': 'Test Company',
            'site_url': 'https://test.com'
        }
        mock_get.return_value = mock_response

        api = HHAPI()
        result = api.get_employer_info(123)

        # Проверяем результат
        assert result['id'] == 123
        assert result['name'] == 'Test Company'

    @patch('src.api.requests.get')  # Исправленный путь
    def test_get_employer_info_failure(self, mock_get):
        """Тест обработки ошибки при получении информации о работодателе"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.HTTPError("Not Found")
        mock_get.return_value = mock_response

        api = HHAPI()

        with pytest.raises(requests.HTTPError):
            api.get_employer_info(999)

    @patch('src.api.requests.get')  # Исправленный путь
    def test_get_employer_vacancies_empty(self, mock_get):
        """Тест получения вакансий когда их нет"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'items': [],
            'pages': 1,
            'found': 0
        }
        mock_get.return_value = mock_response

        api = HHAPI()
        result = api.get_employer_vacancies(123)

        assert result == []
        assert len(result) == 0

    @patch('src.api.requests.get')  # Исправленный путь
    def test_get_employer_vacancies_with_data(self, mock_get):
        """Тест получения вакансий с данными"""
        # Мокируем ответ с одной страницей вакансий
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'items': [
                {'id': 1, 'name': 'Vacancy 1'},
                {'id': 2, 'name': 'Vacancy 2'}
            ],
            'pages': 1,
            'found': 2
        }
        mock_get.return_value = mock_response

        api = HHAPI()
        result = api.get_employer_vacancies(123)

        assert len(result) == 2
        assert result[0]['name'] == 'Vacancy 1'

    @patch('src.api.HHAPI.get_employer_info')  # Исправленный путь
    @patch('src.api.HHAPI.get_employer_vacancies')  # Исправленный путь
    def test_get_all_employers_data_success(self, mock_vacancies, mock_info):
        """Тест получения данных всех компаний"""
        # Мокируем ответы
        mock_info.return_value = {
            'id': 123,
            'name': 'Test Company'
        }
        mock_vacancies.return_value = [
            {'id': 1, 'name': 'Vacancy 1'}
        ]

        api = HHAPI()
        result = api.get_all_employers_data([123])

        # Проверяем структуру результата
        assert 123 in result
        assert 'employer' in result[123]
        assert 'vacancies' in result[123]
        assert result[123]['employer']['name'] == 'Test Company'
        assert len(result[123]['vacancies']) == 1

    @patch('src.api.HHAPI.get_employer_info')  # Исправленный путь
    @patch('src.api.HHAPI.get_employer_vacancies')  # Исправленный путь
    def test_get_all_employers_data_empty_list(self, mock_vacancies, mock_info):
        """Тест обработки пустого списка компаний"""
        api = HHAPI()
        result = api.get_all_employers_data([])

        assert result == {}
        mock_info.assert_not_called()
        mock_vacancies.assert_not_called()

    @patch('src.api.HHAPI.get_employer_info')  # Исправленный путь
    @patch('src.api.HHAPI.get_employer_vacancies')  # Исправленный путь
    def test_get_all_employers_data_exception_handling(self, mock_vacancies, mock_info):
        """Тест обработки исключений при получении данных"""
        mock_info.side_effect = Exception("API Error")
        mock_vacancies.return_value = []

        api = HHAPI()

        # Должно продолжить работу несмотря на ошибку
        result = api.get_all_employers_data([123])

        assert result == {}
