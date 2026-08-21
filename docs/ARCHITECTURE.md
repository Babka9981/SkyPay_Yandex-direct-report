# Архитектура отчётов Яндекс.Директа

## Фактически работающий контур

```text
Eggent polling job
  → .shared/analytics-telegram-router/agent/poll_skypay_analytics.py
  → Telegram Bot API getUpdates
  → фильтрация chat/topic/обращения
  → JSON REQUESTS/NO_REQUESTS
  → general-purpose AI-agent
  → Yandex-direct-report/skill/SKILL.md
  → AI-agent должен вызвать Yandex Direct API
  → AI-agent должен сформировать отчёт
  → AI-agent должен вызвать Telegram sendMessage
```

Direct API и `sendMessage` после маршрутизации не реализованы программным модулем подпроекта. Это инструкции AI-агенту.

## Entry points

### Плановый отчёт

Eggent job `SkyPay Директ понедельник` использует cron `0 5 7 * * 1`, читает skill и должен сформировать отчёт. Timezone отдельным полем не закреплён; prompt трактует запуск как понедельник 10:05 МСК.

### Telegram-запросы

Общий одноразовый poller запускается каждые пять минут:

```bash
python3 /app/data/projects/skypay/.shared/analytics-telegram-router/agent/poll_skypay_analytics.py
```

Direct определяется `message_thread_id=34`. Роутер сам не строит и не отправляет отчёт.

### Диагностический fetcher

`.shared/analytics-telegram-router/scripts/fetch_skypay_analytics_updates.py` потребляет тот же поток updates и изменяет общий offset. Его нельзя использовать параллельно с production poller.

### Макет

`application/generate_mockup.py` только перезаписывает PNG-макет с демонстрационными данными и не является runtime отчёта.

## Общая Telegram-интеграция

Метрика и Директ используют один bot token, поэтому должны иметь один `getUpdates` consumer и общий persistent offset. Второй poller или webhook способен нарушить маршрутизацию.

Сервис выбирается по topic, а не по тексту команды. Поэтому команда, отправленная не в тот topic, может быть передана не тому skill. Chat ID, topic IDs, bot username и набор команд зафиксированы в коде.

## Материалы подпроекта

- `skill/SKILL.md` — текущая operational-спецификация AI-отчёта;
- `application/technical-specification.md` — целевая концепция, не доказательство реализации;
- `application/interface-mockup.html` — статический mockup;
- `application/generate_mockup.py` — генератор PNG на Pillow;
- `config/yandex-direct-topic-id` — topic конфигурация;
- `runtime/` — место для логов и состояния, сейчас Direct-specific runtime почти отсутствует.

## Целевая архитектура

Для детерминированного продукта необходимо отдельно реализовать и протестировать:

1. typed client Direct API/Reports API;
2. модели периодов, валют, атрибуции и KPI;
3. нормализацию/валидацию ответов;
4. HTML renderer с escaping и Telegram chunking;
5. retry/queue/idempotency;
6. CLI или worker entrypoint;
7. тесты на fixtures и API smoke test;
8. monitoring без утечки секретов/персональных данных.

До этого результат зависит от возможностей и поведения выбранной AI-модели.
