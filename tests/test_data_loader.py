from unittest.mock import Mock, patch

from src.data_loader import DataLoader


class TestDataLoader:
    """Минимальные тесты для класса DataLoader"""

    @patch('src.data_loader.DatabaseManager')
    @patch('src.data_loader.HHAPI')
    def test_init(self, mock_hhapi, mock_db_manager):
        """Тест инициализации DataLoader"""
        # Создаем моки
        mock_api_instance = Mock()
        mock_db_instance = Mock()
        mock_hhapi.return_value = mock_api_instance
        mock_db_manager.return_value = mock_db_instance

        # Создаем экземпляр DataLoader
        data_loader = DataLoader()

        # Проверяем, что объекты созданы
        assert data_loader.api == mock_api_instance
        assert data_loader.db_manager == mock_db_instance

    @patch('src.data_loader.DatabaseManager')
    @patch('src.data_loader.HHAPI')
    def test_load_and_save_data(self, mock_hhapi, mock_db_manager):
        """Тест основного метода загрузки и сохранения данных"""
        # Создаем моки
        mock_api_instance = Mock()
        mock_db_instance = Mock()
        mock_hhapi.return_value = mock_api_instance
        mock_db_manager.return_value = mock_db_instance

        # Мокируем данные API
        mock_employers_data = {
            123: {
                'employer': {'id': 123, 'name': 'Company 1'},
                'vacancies': [{'id': 1, 'name': 'Vacancy 1'}]
            }
        }
        mock_api_instance.get_all_employers_data.return_value = mock_employers_data

        # Мокируем COMPANIES
        with patch('src.data_loader.COMPANIES', [{'id': 123}]):
            data_loader = DataLoader()
            data_loader._save_employers_data = Mock()

            # Вызываем тестируемый метод
            data_loader.load_and_save_data()

        # Проверяем основные вызовы
        mock_db_instance.create_database.assert_called_once()
        mock_db_instance.create_tables.assert_called_once()
        mock_api_instance.get_all_employers_data.assert_called_once_with([123])
        data_loader._save_employers_data.assert_called_once_with(mock_employers_data)

    @patch('src.data_loader.DatabaseManager')
    @patch('src.data_loader.HHAPI')
    def test_save_employers_data(self, mock_hhapi, mock_db_manager):
        """Тест сохранения данных работодателей и вакансий"""
        mock_db_instance = Mock()
        mock_db_manager.return_value = mock_db_instance

        data_loader = DataLoader()
        data_loader.db_manager = mock_db_instance

        # Тестовые данные
        employers_data = {
            123: {
                'employer': {'id': 123, 'name': 'Company 1'},
                'vacancies': [{'id': 1, 'name': 'Vacancy 1'}]
            }
        }

        # Вызываем тестируемый метод
        data_loader._save_employers_data(employers_data)

        # Проверяем вызовы для сохранения
        mock_db_instance.insert_employer_data.assert_called_once_with(
            {'id': 123, 'name': 'Company 1'}
        )
        mock_db_instance.insert_vacancy_data.assert_called_once_with(
            {'id': 1, 'name': 'Vacancy 1'}
        )
