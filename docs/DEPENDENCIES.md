# Зависимости отчётов Яндекс.Директа

## Текущий runtime

Подпроект не имеет собственного package manifest. В проверенной среде используется Python 3.11.

Для общего Telegram router требуется:

- `requests`;
- стандартная библиотека Python.

Для пересборки PNG-макета требуется:

- `Pillow`;
- шрифты DejaVu:
  - `DejaVuSans.ttf`;
  - `DejaVuSans-Bold.ttf`;
  - `DejaVuSansMono.ttf`.

Шрифты ожидаются в `/usr/share/fonts/truetype/dejavu/`. Генерация макета не нужна для production-отчёта.

## AI/Eggent

- Eggent scheduler;
- general-purpose AI-agent;
- доступ агента к `skill/SKILL.md`, config и secret-файлам;
- модель, способная корректно выполнять HTTP/API workflow и форматировать HTML.

Модель, провайдер и версия подпроектом не закреплены.

## Внешние сервисы

### Реально вызываемый текущим кодом

- Telegram Bot API `getUpdates` — общий router.

### Требуемые skill, но не реализованные клиентом

- Yandex Direct API v5;
- Yandex Direct Reports API;
- Campaigns/AdGroups/Ads и другие сервисы статусов;
- Telegram Bot API `sendMessage`;
- OAuth 2.0 token со scope `direct:api`.

## Сеть

Необходим исходящий HTTPS-доступ к:

- `api.telegram.org`;
- endpoints Yandex Direct API.

## Пробелы воспроизводимости

Отсутствуют:

- `pyproject.toml`/`requirements.txt`;
- lock-файл и закреплённые версии;
- Direct SDK/API client;
- Dockerfile;
- CI и автоматические тесты;
- формально определённая версия Python.

При развертывании зависимости должны быть зафиксированы на уровне runtime-платформы до появления собственного package manifest.
