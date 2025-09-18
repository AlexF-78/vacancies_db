from unittest.mock import Mock, patch

from src.database import DatabaseManager


class TestDatabaseManager:
    """Тесты для DatabaseManager"""

    def test_init(self):
        db_manager = DatabaseManager()
        assert db_manager.connection is None
        assert db_manager.cursor is None

    @patch('src.database.psycopg2.connect')
    def test_connect(self, mock_connect):
        mock_connection = Mock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = Mock()

        db_manager = DatabaseManager()
        db_manager.connect("test_db")

        assert db_manager.is_connected is True

    def test_close(self):
        mock_connection = Mock()
        mock_cursor = Mock()

        db_manager = DatabaseManager()
        db_manager.connection = mock_connection
        db_manager.cursor = mock_cursor
        db_manager.is_connected = True

        db_manager.close()

        mock_cursor.close.assert_called_once()
        mock_connection.close.assert_called_once()
        assert db_manager.is_connected is False
