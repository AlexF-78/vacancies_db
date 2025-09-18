from src.utils import display_companies, display_vacancies


class TestUtils:
    """Минимальные тесты для утилитных функций"""

    def test_display_vacancies_empty(self, capsys):
        """Тест отображения пустых вакансий"""
        display_vacancies([])

        captured = capsys.readouterr()
        assert "Вакансии:" in captured.out
        assert "Нет данных для отображения" in captured.out

    def test_display_companies_empty(self, capsys):
        """Тест отображения пустых компаний"""
        display_companies([])

        captured = capsys.readouterr()
        assert "Компании:" in captured.out
        assert "Нет данных для отображения" in captured.out

    def test_display_vacancies_with_data(self, capsys):
        """Тест отображения вакансий с данными"""
        vacancies = [{
            'company': 'Test Co',
            'vacancy': 'Test Job',
            'salary': '100000 RUR',
            'url': 'http://test.com'
        }]

        display_vacancies(vacancies)

        captured = capsys.readouterr()
        output = captured.out

        assert "Test Co - Test Job" in output
        assert "Зарплата: 100000 RUR" in output
        assert "http://test.com" in output

    def test_display_companies_with_data(self, capsys):
        """Тест отображения компаний с данными"""
        companies = [{'company': 'Test Co', 'vacancies_count': 5}]

        display_companies(companies)

        captured = capsys.readouterr()
        output = captured.out

        assert "Test Co: 5 вакансий" in output
