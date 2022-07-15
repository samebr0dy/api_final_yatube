# Описание
### О проекте
Проект **"api_final_yatube"** – платформа для блогов, где пользователи могут создавать публикации, комментировать свои и чужие "посты" и подписываться на других авторов.

В данном проекте реализован **REST API (json)**, в котором можно делать запросы на получение публикаций, подписок, комментариев. Также поддерживаются и другие виды запросов, о которых подробно написано на странице `/redoc/`

На данный момент сайт ориентирован только на API-запросы

Версия API – 1.0, **запросы к API идут по пути** `/api/v1/`

### Языки
Большая часть кода написана на Python 3.9, а также присутствует HTML для двух видов страниц:

**ReDoc** с документацией по API и **DRF** с навигацией по API

Сайт создан для русскоязычной аудитории: документация по API реализована на русском языке

# Установка
Все необходимые для работы приложения зависимости находятся в `requirements.txt`

1. Установите репозиторий на Ваш компьтер

`git clone https://github.com/samebr0dy/api_final_yatube.git`

2. Установите виртуальное окружение

**Windows:** `python -m venv venv`  **Linux:** `python3 -m venv venv`

3. Подключите виртуальное окружение

**Windows:** `source venv/Scripts/activate`  **Linux:** `source venv/bin/activate`

4. Обновите установщик PIP

**Windows:** `python -m pip install --upgrade pip`  **Linux:** `python3 -m pip install --upgrade pip`

5. Установите файл зависимостей

**Windows:** `pip install -r requirements.txt`  **Linux:** `pip3 install -r requirements.txt`

6. Выполните миграции

**Windows:** `python manage.py migrate`  **Linux:** `python3 manage.py migrate`

7. Запустите локальный сервер

**Windows:** `python manage.py runserver`  **Linux:** `python3 manage.py runserver`

Если всё было сделано правильно, то у Вас хотя бы запустится тестовый сервер, а вот остальное – как получится, может быть я где-то в самом проекте ошибся, мало ли =)

# Примеры запросов

### Регистрация пользователя и JWT-токена

#### Регистрация пользователя

*Запрос:*

`POST http://127.0.0.1:8000/api/v1/users/`

*Пример **body** запроса:*

```json
{
  "username": "username",
  "password": "password"
}
```

В ответе вернутся данные об новом пользователе: `id`, `username`, `email`

#### Получение JWT-токена

*Запрос:*

`POST http://127.0.0.1:8000/api/v1/jwt/create/`

*В **body** должны быть `username` и `password` пользователя:*

```json
{
  "username": "username",
  "password": "password"
}
```

В ответе будут 2 ключа: **`"refresh"`** – для обновления токена и **`"access"`** – токен для аутентификации в API

*Примерный ответ:*

```json
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJgggciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoicmVwwwVzaCIsImV4cCI6MTY1Nzc0MzYyNnbwanRpIjoigNMzOTQwOTY3MzFmNDZmZjg4Zjc0ZWjkGhnMjI2MzAiLCJ1c2VyX2lkIjoyfQ.n-gQWzsUr5z9HOOjgHt5ZVRRrLRe4Ltb2DV_K2Xves",
    "access": "eyJ0eXAiOiJKV1QiLCJgggciOiJIUzI1NiJ9.eyJ0b2tlbl90ehB1gJWNjZXNzIiwiZXhwIjoxNjU3NzQzNjI3LCJqdGkiOiJiOWYwOTBiMjYxODk0MDZhYWU5NmJiNTEwODQ0NTYyNCIsInVzZXJfaWQiOjJ9.s2zdL3QM0zdrbtf_RX59IxSLzkOS_CG12gKtxqjmP8"
}
```

Теперь для аутентификации в заголовке запроса по ключу `Authorization` нужно отправлять `access` токен после слова `Bearer` и пробела:

`.../?Authorization=Bearer eyJ0eXAiOiJKV1QiLCJgggciOiJIUzI1NiJ9.eyJ0b2tlbl90ehB1gJWNjZXNzI...`


### Получение списка постов

*"Анонимный" запрос:*

`GET http://127.0.0.1:8000/api/v1/posts/?limit=2&offset=0`

*Возможный ответ:*

```json
{
    "count": 4,
    "next": "http://127.0.0.1:8000/api/v1/posts/?limit=2&offset=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "author": "br0dy",
            "text": "lol",
            "pub_date": "2022-07-15T00:46:03.755374Z",
            "image": null
        },
        {
            "id": 2,
            "author": "br0dy",
            "text": "real'no? ДА",
            "pub_date": "2022-07-15T00:46:21.268324Z",
            "image": null
        }
    ]
}
```
