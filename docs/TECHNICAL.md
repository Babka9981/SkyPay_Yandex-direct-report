# Техническое описание отчётов Яндекс.Директа

## Конфигурация

Direct secret:

- `.secrets/yandex-direct.env`;
- `YANDEX_DIRECT_TOKEN`;
- `YANDEX_DIRECT_CLIENT_LOGIN` — обязателен для клиента агентства, может не требоваться владельцу аккаунта.

Telegram secret:

- `../.shared/analytics-telegram-router/.secrets/telegram.env`;
- runtime использует `TELEGRAM_METRIKA_BOT_TOKEN`;
- `TELEGRAM_BOT_TOKEN` сохранён как legacy alias и текущими router scripts не используется.

Topic:

- `config/yandex-direct-topic-id`;
- пример — `config/yandex-direct-topic-id.example`.

Secret-файлы должны иметь mode `0600`. Topic ID не является секретом.

## Расписания

Файл уровня SkyPay:

`../.pi/subagent-schedules/cb679903-43e4-4377-8847-2b216c03f9c6.json`

- analytics poller: `0 */5 * * * *`;
- weekly Direct: `0 5 7 * * 1`.

Нужно отдельно подтвердить timezone scheduler. Наличие schedule JSON не гарантирует автоматическую регистрацию jobs в новой установке Eggent.

## Runtime и логирование

- `runtime/logs/` — ожидаемое место `yandex-direct-agent-errors.log`;
- `runtime/state/` — зарезервировано для Direct-specific state;
- shared `runtime/state/skypay-analytics-telegram-offset` — активный общий offset.

Direct-specific код логирования пока отсутствует. Исторические shared updates могут содержать персональные данные и требуют retention/очистки.

## Безопасные проверки

Синтаксис без запуска сетевых действий и без перезаписи mockup:

```bash
python3 -c '
import ast, pathlib
for name in [
 "application/generate_mockup.py",
 "../.shared/analytics-telegram-router/agent/poll_skypay_analytics.py",
 "../.shared/analytics-telegram-router/scripts/fetch_skypay_analytics_updates.py",
]:
    ast.parse(pathlib.Path(name).read_text())
    print("syntax_ok", name)
'
```

Импорты:

```bash
python3 -c 'import requests, PIL; print(requests.__version__, PIL.__version__)'
```

Расписание:

```bash
python3 -c 'import json, pathlib; json.loads(pathlib.Path("../.pi/subagent-schedules/cb679903-43e4-4377-8847-2b216c03f9c6.json").read_text()); print("ok")'
```

Права:

```bash
stat -c '%a %n' \
  .secrets/yandex-direct.env \
  ../.shared/analytics-telegram-router/.secrets/telegram.env
```

## Команды с побочными эффектами

Не использовать как read-only healthcheck:

- shared poller — получает updates и может изменить offset;
- shared diagnostic fetcher — получает updates, меняет offset и сохраняет сырой ответ;
- `application/generate_mockup.py` — перезаписывает PNG.

## Известные риски

- API-клиент и детерминированный отчёт отсутствуют;
- offset подтверждается до успешного завершения AI-обработки;
- нет persistent queue, retry отчёта и идемпотентности;
- service выбирается topic-ом, а не командой;
- `/direct_30d` распознаётся router, но отдельная строгая семантика в skill не описана;
- инструкции по retry, escaping и chunking существуют только в skill;
- нет тестов и безопасного Direct API smoke-test entrypoint.
