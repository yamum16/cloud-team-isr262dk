# Каталог облачных сервисов

Учебный облачный проект по дисциплине **«Основы облачных технологий»**
(группа ИСР262дк). Справочник моделей облачного обслуживания
**IaaS / PaaS / SaaS** с примерами реальных сервисов и небольшим
веб-приложением, которое отдаёт каталог по HTTP.

## О проекте

Проект нужен, чтобы:

- объяснить разницу между моделями IaaS, PaaS и SaaS;
- показать примеры сервисов каждой модели;
- отработать на учебном приложении развёртывание на виртуальной машине и в Docker.

## Архитектура

| Компонент | Назначение | Связь с другими компонентами |
|-----------|------------|------------------------------|
| Клиент | Браузер или `curl`, отправляет HTTP-запросы | Обращается к веб-приложению по порту 5000 |
| Веб-приложение | `app.py` на Flask, обрабатывает `/` и `/services` | Берёт данные каталога и формирует ответ |
| Данные каталога | Список сервисов по категориям IaaS / PaaS / SaaS | Используются приложением в ответе `/services` |
| Конфигурация | Переменные `APP_TITLE`, `PORT`; шаблон `config/example.env` | Читается приложением при старте |

Схема: `Клиент → HTTP → Веб-приложение (Flask) → Данные каталога`

## Структура репозитория

| Путь | Назначение |
|------|------------|
| `app.py` | веб-приложение (точка запуска) |
| `requirements.txt` | зависимости Python |
| `Dockerfile`, `.dockerignore` | сборка Docker-образа |
| `app/` | каталог для развития исходного кода |
| `docs/service-models.md` | описание моделей IaaS / PaaS / SaaS |
| `docs/services-examples.md` | примеры облачных сервисов |
| `config/example.env` | шаблон конфигурации **без секретов** |
| `reports/` | отчёты по лабораторным работам |

## Технологии

- **Git** и **GitHub**: хранение кода, Issues, ветки, Pull Requests
- **Python 3** и **Flask**: веб-приложение
- **Docker**: контейнеризация приложения
- **Markdown**: документация

## Запуск

Нужны Python 3 и Git.

1. Клонировать репозиторий и перейти в каталог проекта.
2. Создать и активировать виртуальное окружение.
3. Установить зависимости.
4. Запустить приложение.

```bash
git clone https://github.com/yamum16/cloud-team-isr262dk.git
cd cloud-team-isr262dk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Проверка (во втором терминале):

```bash
curl http://127.0.0.1:5000
curl http://127.0.0.1:5000/services
```

Необязательные параметры задаются переменными окружения:
`PORT` (по умолчанию 5000) и `APP_TITLE`. Реальные пароли и ключи в
репозиторий **не добавляются**: см. `config/example.env`.

## Развертывание на виртуальной машине

Выполнено в GitHub Codespaces (облачная Linux-машина GitHub). На обычной
виртуальной машине с Ubuntu команды те же.

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv
git clone https://github.com/yamum16/cloud-team-isr262dk.git
cd cloud-team-isr262dk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export PORT=5000
python app.py
```

Проверка на машине: `curl http://127.0.0.1:5000`.
В Codespaces порт 5000 перенаправляется автоматически — приложение
открывается в браузере кнопкой «Открыть в браузере».

Обновление после изменений в GitHub: `git status`, затем `git pull`.

## Запуск в Docker

Нужен установленный Docker Engine.

```bash
git clone https://github.com/yamum16/cloud-team-isr262dk.git
cd cloud-team-isr262dk
sudo docker build -t cloud-catalog:v1 .
sudo docker run -d --name cloud-app -p 8080:5000 cloud-catalog:v1
```

| Параметр | Значение |
|----------|----------|
| Образ | `cloud-catalog:v1` |
| Контейнер | `cloud-app` |
| Порт | `8080` на хосте → `5000` в контейнере |

Проверка: `sudo docker ps`, `sudo docker logs cloud-app`, `curl http://localhost:8080`.

Свой заголовок можно передать переменной окружения, не меняя образ:

```bash
sudo docker run -d --name cloud-app -p 8080:5000 -e APP_TITLE="Мой каталог" cloud-catalog:v1
```

Секреты (пароли, токены) в Dockerfile и образ не записываются.

Остановка и запуск: `sudo docker stop cloud-app` / `sudo docker start cloud-app`.

## Автор

Жанашева И.М., группа ИСР262дк. Работа выполнена индивидуально.

## Ход работы

| Лабораторная | Что сделано |
|--------------|-------------|
| № 3 | Issues, ветки, Pull Requests, review — [отчёт](reports/lab3.md) |
| № 4 | Документация README, прототип приложения — [отчёт](reports/lab4.md) |
| № 6 | Развертывание из GitHub на виртуальной машине |
| № 7 | Контейнеризация: Dockerfile, .dockerignore, запуск в Docker |

Справочные материалы: [модели обслуживания](docs/service-models.md),
[примеры сервисов](docs/services-examples.md),
[синтаксис Markdown на GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).

## Настройка облачного хранилища

Приложение работает с любым S3-совместимым хранилищем (MinIO, Amazon S3 и др.).
Параметры подключения задаются переменными окружения:

| Переменная | Назначение |
|---|---|
| STORAGE_ENDPOINT | адрес хранилища, например http://localhost:9000 |
| STORAGE_BUCKET | имя bucket |
| STORAGE_ACCESS_KEY | ключ доступа |
| STORAGE_SECRET_KEY | секретный ключ |
| STORAGE_REGION | регион (для MinIO можно us-east-1) |

```bash
cp .env.example .env        # заполнить своими значениями
pip install -r requirements.txt
python app/storage_demo.py  # загрузка, список объектов lab9/, получение обратно
```

Нельзя публиковать: `.env`, файлы `config/*.env` (кроме example.env), ключи и пароли.
Перед коммитом проверяйте `git status`.

## Автоматические проверки

При каждом push и Pull Request запускается workflow
[Project CI](.github/workflows/ci.yml): установка зависимостей, Ruff и pytest
на Python 3.11 и 3.12. Локально то же самое:

```bash
pip install -r requirements-dev.txt
python -m ruff check app.py app tests
python -m pytest -q
```

## Сборка Docker-образа в CI

Workflow [Docker Image CI](.github/workflows/docker-build.yml) собирает образ
`cloud-catalog:isr262dk-<sha>` через Buildx (без публикации), запускает контейнер
и проверяет `GET /health`. Типовая ошибка: неверное имя файла в `COPY` —
сборка падает на шаге Build image с сообщением `not found`.
