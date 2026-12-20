# Конфигуратор ПК (PC Configurator)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Учебное веб-приложение на **Flask** и **SQLAlchemy** для подбора и заказа комплектующих ПК: каталог с фильтрацией, интерактивный конфигуратор с проверкой совместимости, автоподбор по бюджету и сценарию, готовые сборки, корзина, личный кабинет и панель администратора.

## Скриншоты

### Конфигуратор ПК
![Конфигуратор ПК](docs/screenshots/builder.png)

### Автоподбор сборки по бюджету
![Автоподбор сборки](docs/screenshots/autopick.png)

### Готовые сборки ПК
![Готовые сборки ПК](docs/screenshots/ready-builds.png)

## Возможности

- **Каталог комплектующих**: **338 товаров** в 7 категориях (`CPU`: 49, `GPU`: 48, `Материнские платы`: 48, `ОЗУ`: 48, `Накопители`: 47, `БП`: 49, `Корпуса`: 49) с поиском, фильтрацией по категории/бренду/цене/источнику и локальными фотографиями.
- **Конфигуратор ПК**: пошаговый выбор деталей с проверкой совместимости по сокету CPU/платы, типу памяти (`DDR4`/`DDR5`), мощности БП (`TDP + 250 Вт`) и форм-фактору корпуса.
- **Автоподбор сборки**: подбор сбалансированной конфигурации под бюджет, профиль (`офис`, `дом`, `игры`, `монтаж/3D`, `стриминг`), приоритет, разрешение и платформу (`AM4`/`AM5`/`LGA1700`) с переносом в конфигуратор.
- **Готовые сборки**: **30** предсобранных конфигураций с описанием и составом.
- **Корзина и заказы**: гостевая и пользовательская корзина (при входе/регистрации гостевые позиции автоматически переносятся в аккаунт), оформление заказа с проверкой телефона и защитой страницы подтверждения от чужого просмотра.
- **Личный кабинет и админ-панель**: сохранённые сборки, история заказов, смена пароля, уведомления об отмене заказов, CRUD комплектующих с валидацией и защитой от удаления используемых позиций.

## Технологический стек

- **Backend**: Python 3.10+, Flask 3.0.3, Flask-Login 0.6.3, Flask-SQLAlchemy 3.1.1, Werkzeug (хеширование паролей)
- **БД**: SQLite (по умолчанию `instance/pc_picker.db`, настраивается через `DATABASE_URL`)
- **Frontend**: Jinja2, HTML5, CSS3, Bootstrap 5.3.3 (CDN)

## Структура проекта

```text
PC-configurator/
├── app/
│   ├── __init__.py             # Фабрика приложения Flask, .env, CSP и security headers
│   ├── constants.py            # Категории, статусы заказов и константы
│   ├── models.py               # Модели SQLAlchemy (User, Component, ReadyBuild, Order и др.)
│   ├── security.py             # Совместимый тип EncryptedText (учебная заглушка)
│   ├── seed.py                 # Первичное заполнение БД (338 комплектующих, 30 сборок)
│   ├── blueprints/             # main, catalog, builder, autopick, shop, auth, account, admin
│   ├── services/               # compatibility, autopicker, cart_service, utils
│   ├── static/
│   │   ├── css/styles.css
│   │   └── images/
│   │       ├── components/     # Локальные фото комплектующих (338 файлов .webp)
│   │       ├── builds/         # Локальные фото готовых сборок (30 файлов .jpg)
│   │       └── generated/builds/ # Резервные SVG-иллюстрации сборок
│   └── templates/              # Jinja2-шаблоны
├── tests/
│   └── test_app.py             # Интеграционные и дымовые тесты (unittest)
├── .env.example                # Пример конфигурации окружения
├── pythonanywhere_wsgi.py      # Шаблон WSGI для развёртывания на PythonAnywhere
├── requirements.txt            # Зависимости Python
├── run.py                      # Точка входа (создаёт БД, запускает seed и dev-сервер)
├── PRODUCT_LISTS.md            # Списки товаров по категориям
├── PROJECT_DESCRIPTION.md      # Краткое описание учебной версии
├── LICENSE
└── README.md
```

## Установка и запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# При необходимости задайте свой SECRET_KEY в .env
python run.py
```

Приложение будет доступно по адресу `http://127.0.0.1:5000`.

На Linux/macOS активация окружения и копирование файла конфигурации:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

### Переменные окружения (`.env`)

| Переменная | Назначение | По умолчанию |
| --- | --- | --- |
| `SECRET_KEY` | Секретный ключ Flask-сессий | случайный эфемерный ключ при запуске |
| `DATABASE_URL` | URI базы данных SQLAlchemy | `sqlite:///pc_picker.db` |
| `USE_HTTPS` | Включает `Secure`-cookies, HSTS и `ssl_context='adhoc'` | `0` |
| `FLASK_DEBUG` | Режим отладки Flask | `0` |

## Тестовые учётные записи

При первом запуске `seed.py` автоматически создаёт пользователей:

| Роль | Логин | Пароль |
| --- | --- | --- |
| Администратор | `admin` | `admin123` |
| Пользователь | `student` | `student123` |

> **Примечание по безопасности:** проект является учебным. Класс `app.security.EncryptedText` хранит контактные поля заказа (`customer_name`, `phone`, `email`, `delivery_address`, `note`) в открытом виде для совместимости без криптобиблиотек, а `run.py` создаёт тестовых пользователей с известными паролями. Для реального продакшена необходимо включить шифрование персональных данных, обязательный постоянный `SECRET_KEY`, CSRF-защиту форм и сменить учётные данные по умолчанию.

Если ранее запускалась старая версия, удалите локальный файл `instance/pc_picker.db`, чтобы БД пересоздалась с актуальным каталогом.

## Развёртывание на PythonAnywhere

1. Загрузите проект в домашнюю директорию и создайте виртуальное окружение с `pip install -r requirements.txt`.
2. Создайте manual Flask web app и скопируйте содержимое `pythonanywhere_wsgi.py` в WSGI-файл, указав ваш путь.
3. Добавьте static mapping: `/static/` → `/home/<username>/<project_folder>/app/static/`.
4. Создайте `.env` с постоянным `SECRET_KEY` и нажмите **Reload**.

## Тестирование

```powershell
python -B -m py_compile run.py pythonanywhere_wsgi.py app\__init__.py app\constants.py app\models.py app\security.py app\seed.py app\blueprints\*.py app\services\*.py tests\test_app.py
python -B -m unittest discover -s tests -v
```

Тесты проверяют первичное заполнение БД (338 комплектующих, 30 готовых сборок), правила совместимости и автоподбора, перенос гостевой корзины при входе, защиту `/shop/order-success/<id>` от чужого доступа, валидацию форм конфигуратора и админ-панели.

## Лицензия

Проект распространяется под лицензией [MIT](LICENSE).
