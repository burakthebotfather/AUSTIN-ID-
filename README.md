# tg-id-bot

Telegram-бот, который возвращает `chat_id`, `thread_id` и `user_id` для любого сообщения.

## Команды

| Команда | Описание |
|---|---|
| `/start` | Приветствие |
| `/id` | Показать все ID |
| любое сообщение | Показать все ID |

## Запуск локально

```bash
pip install -r requirements.txt
export BOT_TOKEN=ваш_токен
python bot.py
```

## Деплой на Railway

1. Создай новый проект на [railway.app](https://railway.app)
2. Подключи этот репозиторий
3. В настройках проекта добавь переменную окружения:
   - `BOT_TOKEN` — токен от [@BotFather](https://t.me/BotFather)
4. Railway автоматически запустит `Procfile`
