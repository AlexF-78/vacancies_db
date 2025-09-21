from unittest.mock import Mock

from src.menu import MenuManager


def test_menu_manager_creation():
    """Простой тест создания меню"""
    mock_db = Mock()
    menu = MenuManager(mock_db)
    assert menu.db_manager == mock_db


def test_menu_has_exit_option():
    """Тест что есть опция выхода"""
    mock_db = Mock()
    menu = MenuManager(mock_db)
    assert "0" in menu.menu_options
    assert menu.menu_options["0"]["name"] == "Выход"


def test_exit_returns_false():
    """Тест, что выход возвращает False"""
    mock_db = Mock()
    menu = MenuManager(mock_db)
    assert menu._exit() is False
