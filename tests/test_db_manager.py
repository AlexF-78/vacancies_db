from unittest.mock import Mock, patch

from src.db_manager import DBManager


class TestDBManager:
    """Тесты для DBManager"""

    @patch('src.db_manager.psycopg2.connect')
    def test_init_and_close(self, mock_connect):
        """Тест инициализации и закрытия"""
        mock_connection = Mock()
        mock_connect.return_value = mock_connection

        # Тест инициализации
        db_manager = DBManager()
        assert db_manager.connection == mock_connection

        # Тест закрытия
        db_manager.close()
        mock_connection.close.assert_called_once()

    @patch('src.db_manager.psycopg2.connect')
    def test_methods_return_empty_list_on_error(self, mock_connect):
        """Тест, что методы возвращают пустой список при ошибке"""
        mock_connection = Mock()
        mock_connect.return_value = mock_connection

        # Мокируем ошибку при создании курсора
        mock_connection.cursor.side_effect = Exception("DB error")

        db_manager = DBManager()

        # Все методы должны вернуть пустые списки/значения при ошибке
        assert db_manager.get_companies_and_vacancies_count() == []
        assert db_manager.get_all_vacancies() == []
        assert db_manager.get_avg_salary() == 0.0
        assert db_manager.get_vacancies_with_keyword('test') == []
