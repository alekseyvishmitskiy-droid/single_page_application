# SPA Таблица (Django REST Framework + React + PostgreSQL)

Одностраничное веб-приложение для отображения, сортировки, фильтрации и серверной пагинации данных.

## Структура проекта

```text
single_page_application/
├── .github/workflows/        # CI/CD пайплайн (GitHub Actions: flake8 + pytest)
├── backend/                  # Django + DRF API, тесты, сидер БД
│   ├── config/               # Настройки проекта, маршрутизация, WSGI/ASGI
│   ├── items/                # Приложение с моделью, API, тестами и командой заполнения БД
│   ├── .flake8               # Конфигурация линтера PEP8
│   ├── pytest.ini            # Конфигурация тестов и порога покрытия (75%)
│   └── Dockerfile
├── frontend/                 # React SPA (без сторонних табличных и валидационных библиотек)
│   ├── src/
│   └── Dockerfile
├── nginx/                    # Конфигурация Reverse Proxy
│   └── nginx.conf
├── .env.example              # Шаблон переменных окружения
├── docker-compose.yml        # Оркестрация сервисов (db, backend, frontend, nginx)
└── README.md
```

## Установка и запуск

1. Клонируйте репозиторий и перейдите в директорию проекта:
   ```bash
   git clone <url-репозитория>
   cd single_page_application
   ```

2. Создайте файл переменных окружения .env на основе шаблона:
   ```bash
   cp .env.example .env
   ```

3. Соберите и запустите контейнеры (миграции и заполнение БД 55 записями выполнятся автоматически):
   ```bash
   docker-compose up --build -d
   ```

4. Откройте в браузере:
   - **Веб-интерфейс (SPA):** http://localhost:8080/
   - **Swagger документация API:** http://localhost:8080/api/docs/

## Проверка качества кода (PEP8) и тесты

```bash
docker-compose exec backend flake8
docker-compose exec backend pytest --create-db
```