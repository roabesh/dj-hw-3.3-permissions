# Backend для приложения с объявлениями

Django REST Framework приложение для управления объявлениями с фильтрацией, валидацией и аутентификацией.

## 📋 Описание

Мобильное приложение с объявлениями, где пользователи могут создавать и просматривать объявления. Реализованы:

- Создание и просмотр объявлений
- Фильтрация по дате, статусу и автору
- Аутентификация через токены
- Валидация (максимум 10 открытых объявлений на пользователя)
- Rate limiting для защиты от ботов

## 🚀 Возможности

### Объявления
- **Статусы**: `OPEN` (открыто), `CLOSED` (закрыто)
- **Создание**: только для авторизованных пользователей
- **Просмотр**: доступен всем
- **Обновление/Удаление**: только автор объявления

### Фильтрация
- По дате создания (`created_at_after`, `created_at_before`)
- По статусу (`status=OPEN` или `status=CLOSED`)
- По создателю (`creator=user_id`)

### Безопасность
- Token Authentication
- Rate Limiting:
  - Неавторизованные пользователи: 10 запросов/минуту
  - Авторизованные пользователи: 20 запросов/минуту
- Права доступа на уровне объектов

## 🛠 Технологии

- Python 3.13
- Django 6.0
- Django REST Framework 3.16
- PostgreSQL
- django-filter

## 📦 Установка

### 1. Клонируйте репозиторий

```bash
git clone git@github.com:roabesh/dj-hw-3.3-permissions.git
cd dj-hw-3.3-permissions
```

### 2. Создайте виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate  # Для Linux/Mac
# .venv\Scripts\activate  # Для Windows
```

### 3. Установите зависимости

```bash
pip install -r api_with_restrictions/requirements.txt
```

### 4. Настройте базу данных

Создайте базу данных PostgreSQL:

```bash
psql -U postgres -c "CREATE DATABASE netology_classified_ads;"
```

### 5. Примените миграции

```bash
cd api_with_restrictions
python manage.py migrate
```

### 6. Создайте суперпользователя

```bash
python manage.py createsuperuser
```

### 7. Запустите сервер

```bash
python manage.py runserver
```

Приложение будет доступно по адресу: `http://127.0.0.1:8000`

## 🔑 Получение токена

### Через админку Django

1. Перейдите в админку: `http://127.0.0.1:8000/admin/`
2. Войдите под суперпользователем
3. Создайте токен для пользователя в разделе "Tokens"

### Через команду

```bash
python manage.py drf_create_token <username>
```

## 📝 Примеры использования API

### Просмотр всех объявлений (без авторизации)

```bash
curl http://127.0.0.1:8000/api/advertisements/
```

### Создание объявления (требуется токен)

```bash
curl -X POST http://127.0.0.1:8000/api/advertisements/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "title": "Шкаф IKEA",
    "description": "Срочно продам"
  }'
```

### Обновление статуса объявления

```bash
curl -X PATCH http://127.0.0.1:8000/api/advertisements/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{"status": "CLOSED"}'
```

### Удаление объявления

```bash
curl -X DELETE http://127.0.0.1:8000/api/advertisements/1/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### Фильтрация по статусу

```bash
curl "http://127.0.0.1:8000/api/advertisements/?status=OPEN"
```

### Фильтрация по дате

```bash
curl "http://127.0.0.1:8000/api/advertisements/?created_at_after=2025-12-01&created_at_before=2025-12-31"
```

### Фильтрация по создателю

```bash
curl "http://127.0.0.1:8000/api/advertisements/?creator=1"
```

## 📚 Структура проекта

```
api_with_restrictions/
├── advertisements/          # Приложение объявлений
│   ├── migrations/         # Миграции базы данных
│   ├── admin.py           # Настройки админки
│   ├── filters.py         # Фильтры для API
│   ├── models.py          # Модели данных
│   ├── serializers.py     # Сериализаторы DRF
│   └── views.py           # ViewSets и права доступа
├── api_with_restrictions/  # Основной проект
│   ├── settings.py        # Настройки Django
│   └── urls.py            # Маршруты URL
├── manage.py              # Управление Django
├── requirements.txt       # Зависимости Python
└── requests-examples.http # Примеры HTTP запросов
```

## 🔒 Права доступа

| Действие | Требования |
|----------|-----------|
| Список объявлений (GET) | Без авторизации |
| Просмотр объявления (GET) | Без авторизации |
| Создание (POST) | Авторизация обязательна |
| Обновление (PUT/PATCH) | Авторизация + быть автором |
| Удаление (DELETE) | Авторизация + быть автором |

## ⚠️ Валидация

- Пользователь не может иметь более 10 открытых объявлений одновременно
- При попытке создать 11-е объявление со статусом `OPEN` вернется ошибка валидации
- Можно закрыть объявление (установить статус `CLOSED`) и создать новое

## 🔧 Настройки

### Rate Limiting

В `settings.py` настроены лимиты запросов:

```python
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_RATES': {
        'anon': '10/minute',    # Для неавторизованных
        'user': '20/minute',    # Для авторизованных
    }
}
```

### База данных

По умолчанию используется PostgreSQL. Настройки в `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'netology_classified_ads',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

## 📸 Скриншоты

Примеры работы API доступны в папке `screenshots/`:
- Успешный запрос
- Неправильный токен
- Фильтрация по дате
- Ошибка валидации

## 🐛 Важно

Приложение называется `advertisements` - такие слова являются триггерами для блокировщиков рекламы (например, uBlock Origin). Рекомендуется отключить блокировщик при работе с приложением.

## 📄 Лицензия

Учебный проект для курса Netology

## 👨‍💻 Автор

Выполнено в рамках домашнего задания курса "Django REST framework: фильтрация, валидация и аутентификация"

