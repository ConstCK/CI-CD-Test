# Programming Languages Database

Тестовый Django проект для отображения информации о языках программирования и их библиотеках.

## Особенности проекта

- 🐍 Django 5.0 веб-приложение
- 🐘 PostgreSQL база данных
- 🐳 Docker Compose для запуска
- 📊 Информация о популярных языках программирования
- 📚 Библиотеки и фреймворки для каждого языка
- 🎨 Современный UI/UX дизайн
- ✅ Покрытие тестами
- 📝 Мок данные для быстрого старта

## Структура проекта

```
cicd/
├── config/                 # Настройки Django проекта
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── languages/             # Основное приложение
│   ├── management/        # Management команды
│   │   └── commands/
│   │       └── load_mock_data.py
│   ├── templates/         # HTML шаблоны
│   ├── models.py          # Модели данных
│   ├── views.py           # Представления
│   ├── urls.py            # URL маршруты
│   ├── admin.py           # Админ панель
│   └── tests.py           # Тесты
├── templates/             # Базовые шаблоны
├── docker-compose.yml     # Docker Compose конфигурация
├── Dockerfile             # Docker образ
├── requirements.txt       # Python зависимости
├── manage.py              # Django management скрипт
└── README.md              # Документация
```

## Технологии

- **Backend**: Django 5.0.1
- **Database**: PostgreSQL 16
- **Containerization**: Docker & Docker Compose
- **Testing**: Django TestCase
- **ORM**: Django ORM

## Быстрый старт

### Предварительные требования

- Docker
- Docker Compose

### Установка и запуск

1. **Клонируйте репозиторий (или перейдите в директорию проекта)**

```bash
cd cicd
```

2. **Настройте переменные окружения (опционально)**

Файл `.env` уже создан с настройками по умолчанию. При необходимости отредактируйте его:

```bash
# Редактируйте .env файл для изменения настроек
# Например, измените SECRET_KEY для продакшена
```

Или скопируйте `env.example` и настройте под себя:

```bash
cp env.example .env
```

3. **Запустите Docker Compose**

```bash
docker-compose up -d --build
```

Эта команда:
- Создаст и запустит PostgreSQL контейнер
- Создаст и запустит Django контейнер
- **Автоматически выполнит миграции**
- **Автоматически загрузит мок данные**
- Автоматически установит все зависимости

4. **Создайте суперпользователя (опционально)**

```bash
docker-compose exec web python manage.py createsuperuser
```

7. **Откройте браузер**

Приложение доступно по адресу: http://localhost:8000

Админ панель: http://localhost:8000/admin

## Доступные страницы

- `/` - Главная страница
- `/languages/` - Список всех языков программирования
- `/languages/<id>/` - Детальная информация о языке
- `/languages/<id>/libraries/` - Библиотеки конкретного языка
- `/libraries/` - Список всех библиотек
- `/libraries/<id>/` - Детальная информация о библиотеке
- `/admin/` - Админ панель Django

## Управление

### Остановить контейнеры

```bash
docker-compose down
```

### Посмотреть логи

```bash
docker-compose logs -f web
```

### Перезапустить контейнеры

```bash
docker-compose restart
```

### Выполнить команду в контейнере

```bash
docker-compose exec web python manage.py <command>
```

## Тестирование

Запустить все тесты через docker-compose:

```bash
docker-compose --profile test run --rm test
```

Или запустить тесты в работающем контейнере:

```bash
docker-compose exec web python manage.py test --verbosity=2
```

Запустить конкретный тест:

```bash
docker-compose exec web python manage.py test languages.tests.LanguageModelTest
```

## Management команды

### load_mock_data

Загружает тестовые данные о языках программирования и библиотеках:

```bash
docker-compose exec web python manage.py load_mock_data
```

Данные включают:
- 5 популярных языков программирования (Python, JavaScript, Java, C++, C#)
- По 4-5 библиотек для каждого языка
- Подробные описания и статистику

## Модели данных

### Language (Язык программирования)

- `name` - Название языка
- `description` - Подробное описание
- `year_created` - Год создания
- `creator` - Создатель
- `paradigm` - Парадигма программирования
- `typing` - Типизация
- `website` - Официальный сайт
- `popularity_rank` - Рейтинг популярности
- `use_cases` - Основные применения

### Library (Библиотека)

- `name` - Название библиотеки
- `language` - Связь с языком программирования
- `description` - Подробное описание
- `short_description` - Краткое описание
- `version` - Версия
- `website` - Официальный сайт
- `github_url` - URL репозитория на GitHub
- `documentation_url` - URL документации
- `category` - Категория
- `downloads` - Количество загрузок
- `stars` - GitHub stars
- `license` - Лицензия

## Разработка без Docker

Если хотите запустить проект без Docker:

1. **Установите PostgreSQL**

2. **Создайте виртуальное окружение**

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. **Установите зависимости**

```bash
pip install -r requirements.txt
```

4. **Настройте .env файл**

Измените `POSTGRES_HOST` на `localhost`:

```
POSTGRES_HOST=localhost
```

5. **Выполните миграции и запустите сервер**

```bash
python manage.py migrate
python manage.py load_mock_data
python manage.py runserver
```

## Тестирование функционала

После запуска проекта и загрузки мок данных, вы можете:

1. Открыть главную страницу и увидеть приветственное сообщение
2. Перейти к списку языков программирования (Python, JavaScript, Java, C++, C#)
3. Просмотреть детальную информацию о каждом языке
4. Изучить библиотеки для каждого языка (Django, Flask, React, Vue.js и др.)
5. Просмотреть детальную информацию о библиотеках со статистикой

## Производительность

Проект использует:
- `select_related` для оптимизации запросов с FK
- Индексы на популярные поля
- Пагинация не требуется для текущего объема данных, но может быть добавлена

## Безопасность

⚠️ **Важно**: Это тестовый проект!

- Не используйте `DEBUG=True` в продакшене
- Измените `SECRET_KEY` на случайное значение
- Настройте `ALLOWED_HOSTS`
- Используйте переменные окружения для конфиденциальных данных
- Настройте HTTPS
- Используйте сильные пароли для БД

## Лицензия

Тестовый проект для демонстрационных целей.

## Автор

Проект создан в качестве тестового задания.

## Поддержка

При возникновении проблем:

1. Проверьте, что Docker запущен
2. Проверьте логи: `docker-compose logs -f`
3. Убедитесь, что порты 8000 и 5432 свободны
4. Попробуйте пересоздать контейнеры: `docker-compose down -v && docker-compose up -d`
