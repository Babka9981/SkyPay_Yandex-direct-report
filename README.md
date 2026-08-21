# Yandex Direct report

Изолированный подпроект отчётов Яндекс.Директа.

- `application/` — техническое задание, макет и генератор макета.
- `skill/` — инструкция Eggent для построения отчёта.
- `config/` — ID Telegram-топика и пример конфигурации.
- `.secrets/yandex-direct.env` — доступ к API Директа (mode 0600, не коммитить).
- `runtime/` — журналы и временное состояние (не коммитить).

Общий Telegram bot token хранится в `.shared/analytics-telegram-router/.secrets/telegram.env` в корне SkyPay.

## Документация

- [Описание продукта](docs/PRODUCT.md)
- [Архитектура](docs/ARCHITECTURE.md)
- [Зависимости](docs/DEPENDENCIES.md)
- [Техническое описание](docs/TECHNICAL.md)
- [Развертывание с нуля для AI-агента](docs/AI_DEPLOYMENT.md)
