# PokemonBattle E2E Tests

Автоматизированные end-to-end тесты для приложения PokemonBattle.

## 🚀 Технологии

- Python 3.11+
- Pytest
- Selenium WebDriver
- Allure Reports
- WebDriver Manager

## 📋 Требования

- Python 3.11 или выше
- Chrome браузер

## Установка и запуск
1. Создать виртуальное окружение
# Windows
python -m venv .venv
.venv\Scripts\activate.ps1

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate

2. Установите зависимости:
```bash
pip install -r requirements
```

3. Запустите тесты:
```bash
pytest tests/e2e
```

## Структура проекта

pokemonbattle_e2e_tests/
├── data/
    ├── api_constanse.py                  # Данные для API, UI
    └── card_data.py                      # Данные тестовой карты
├── helpers                               # Хелперы
├── fixtures/                             # Фикстуры
├── pages/
│   ├── base_page.py                      # Базовый класс для страниц
    ├── login_page.py                     # Page Object для страницы логина
    ├── payment_page.py                   # Page Object для страницы платежа
    ├── pokemons_page.py                  # Page Object для страницы покемонов
    ├── premium_page.py                   # Page Object для страницы премиума
    └── trainer_page.py                   # Page Object для страницы тренера
├── tests/
    └── e2e/
      └── test_pokemonbattle_e2e.py       # E2E тесты
    └── screeshots                        # Скриншот тесты
├── conftest.py                           # Данные pytest
├── requirements.txt                      # Зависимости
└── README.md                             # Документация
