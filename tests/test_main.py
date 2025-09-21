from unittest.mock import Mock, patch


def test_main_smoke_test():
    """Простой smoke-тест для main"""
    # Мокируем всё что может вызвать проблемы
    with patch('main.setup_logging'), \
            patch('main.DataLoader'), \
            patch('main.DBManager'), \
            patch('main.MenuManager') as mock_menu, \
            patch('main.input'):
        # Настраиваем быстрый выход
        mock_menu_instance = Mock()
        mock_menu.return_value = mock_menu_instance
        mock_menu_instance.handle_choice.return_value = False

        # Импортируем и запускаем
        from main import main
        main()  # Должен завершиться без ошибок
