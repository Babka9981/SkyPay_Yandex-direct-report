# Инструкция AI-агенту: развертывание отчётов Яндекс.Директа с нуля

## Важное ограничение

Сейчас подпроект не содержит программного клиента Direct API. Развертывание восстанавливает agent-driven workflow, а не самостоятельный сервис. Не утверждай обратное и не считай наличие skill доказательством end-to-end реализации.

## Что прочитать до действий

1. `README.md`;
2. `docs/PRODUCT.md`;
3. `docs/ARCHITECTURE.md`;
4. `docs/DEPENDENCIES.md`;
5. `docs/TECHNICAL.md`;
6. `skill/SKILL.md`;
7. `application/technical-specification.md` — как целевую спецификацию;
8. `../.shared/analytics-telegram-router/README.md`;
9. затем общий poller и schedule JSON.

Mockup-файлы не использовать как источник production-данных.

## 1. Human gates

До изменений человек должен подтвердить:

- deployment path или согласованную замену абсолютных путей;
- Direct account/client login и права OAuth token;
- Telegram chat/topic и bot username;
- отсутствие webhook и конкурирующих `getUpdates` consumers;
- timezone и право регистрировать scheduled jobs;
- допустимый способ первого API/Telegram smoke test.

Не проси и не выводи значения токенов в чате.

## 2. Подготовка структуры

Проверь наличие:

```text
Yandex-direct-report/{application,config,docs,skill,.secrets,runtime/logs,runtime/state}
.shared/analytics-telegram-router/{agent,.secrets,runtime/state}
```

```bash
mkdir -p Yandex-direct-report/runtime/{logs,state}
mkdir -p .shared/analytics-telegram-router/runtime/state
chmod 700 Yandex-direct-report/runtime/{logs,state}
chmod 700 .shared/analytics-telegram-router/runtime/state
```

Для router нужен Python 3 и `requests`. Pillow/DejaVu нужны только для пересборки mockup. Если используется virtualenv, обнови Python path scheduled job либо гарантируй зависимости в вызываемом `python3`.

## 3. Секреты и config

Человек локально создаёт:

- `Yandex-direct-report/.secrets/yandex-direct.env` из example;
- `.shared/analytics-telegram-router/.secrets/telegram.env` из example;
- `Yandex-direct-report/config/yandex-direct-topic-id`.

Обязательные имена:

- `YANDEX_DIRECT_TOKEN`;
- `YANDEX_DIRECT_CLIENT_LOGIN` при агентском аккаунте;
- `TELEGRAM_METRIKA_BOT_TOKEN`.

```bash
chmod 600 Yandex-direct-report/.secrets/yandex-direct.env
chmod 600 .shared/analytics-telegram-router/.secrets/telegram.env
```

Проверяй наличие и права, но не печатай значения.

## 4. Безопасная локальная проверка

1. Выполни AST/import/JSON checks из `TECHNICAL.md`.
2. Проверь, что topic-файл содержит одно десятичное значение и согласован с router/prompt.
3. Проверь symlink `../skills/yandex-direct-report` на `Yandex-direct-report/skill`.
4. Проверь доступность API endpoints по сети без публикации authorization headers.
5. Не запускай shared fetcher и не генерируй mockup без отдельной необходимости.

## 5. Eggent jobs

Нужны:

1. единый analytics poller каждые пять минут;
2. weekly Direct AI-job по понедельникам.

Используй существующий schedule JSON как спецификацию, но регистрируй jobs способом целевой Eggent-инсталляции. Проверь timezone. Weekly job сначала оставь выключенным.

## 6. Контролируемая end-to-end проверка

Готовой команды Direct API smoke test в проекте нет. С разрешения человека:

1. проверь OAuth token минимальным read-only запросом;
2. не изменяй кампании, ставки, бюджеты или объявления;
3. выполни один poller run в согласованное время;
4. отправь тестовую команду в Direct topic;
5. проверь, что агент читает `skill/SKILL.md`, не выдумывает метрики, учитывает валюту/атрибуцию и HTML-экранирует данные;
6. проверь доставку в правильный topic и отсутствие секретов/персональных данных в логах;
7. только после успешной проверки включи weekly job.

## 7. Критерии готовности

- секреты mode `0600`, runtime mode `0700`;
- ровно один Telegram `getUpdates` consumer;
- Direct OAuth read access подтверждён;
- client login, topic и timezone согласованы;
- ручной отчёт прошёл end-to-end;
- владелец явно принимает зависимость результата от AI-модели и отсутствие детерминированного Direct-клиента.

Если требуется воспроизводимый production-продукт, остановись и инициируй отдельную разработку API client/report renderer/test suite вместо имитации готовности инструкциями агента.
