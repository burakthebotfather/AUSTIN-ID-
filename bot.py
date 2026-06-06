import logging
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
active = True


def get_ids(update: Update) -> dict:
    message = update.message or update.channel_post

    chat_id = message.chat.id
    thread_id = message.message_thread_id

    # Если сообщение переслано — берём id оригинального отправителя
    if message.forward_origin and hasattr(message.forward_origin, "sender_user"):
        user_id = message.forward_origin.sender_user.id
        forwarded = True
    else:
        user_id = message.from_user.id if message.from_user else None
        forwarded = False

    return {
        "chat_id": chat_id,
        "thread_id": thread_id,
        "user_id": user_id,
        "forwarded": forwarded,
    }


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global active
    active = True
    await update.message.reply_text(
        "👋 Привет! Я покажу тебе chat_id, thread_id и user_id.\n\n"
        "Команды:\n"
        "  /id — получить ID прямо сейчас\n"
        "  /stop — перестать отвечать на сообщения\n\n"
        "Или просто напиши любое сообщение — я отвечу с теми же данными.\n"
        "Для пересланных сообщений покажу ID оригинального отправителя."
    )


async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global active
    active = False
    await update.message.reply_text("🔇 Бот замолчал. Напиши /start чтобы снова активировать.")


async def cmd_id(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    ids = get_ids(update)
    label = "📋 <b>Идентификаторы (оригинал пересланного)</b>" if ids["forwarded"] else "📋 <b>Идентификаторы</b>"
    lines = [
        label,
        "",
        f"💬 <b>chat_id:</b> <code>{ids['chat_id']}</code>",
        f"🧵 <b>thread_id:</b> <code>{ids['thread_id'] or '—'}</code>",
        f"👤 <b>user_id:</b> <code>{ids['user_id'] or '—'}</code>",
    ]
    await update.message.reply_text("\n".join(lines), parse_mode="HTML")


async def echo_ids(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not active:
        return
    ids = get_ids(update)
    label = "📋 <b>Идентификаторы (оригинал пересланного)</b>" if ids["forwarded"] else "📋 <b>Идентификаторы этого сообщения</b>"
    lines = [
        label,
        "",
        f"💬 <b>chat_id:</b> <code>{ids['chat_id']}</code>",
        f"🧵 <b>thread_id:</b> <code>{ids['thread_id'] or '—'}</code>",
        f"👤 <b>user_id:</b> <code>{ids['user_id'] or '—'}</code>",
    ]
    await update.message.reply_text("\n".join(lines), parse_mode="HTML")


def main() -> None:
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable is not set")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))
    app.add_handler(CommandHandler("id", cmd_id))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, echo_ids))
    logger.info("Бот запущен...")
    app.run_polling()


if __name__ == "__main__":
    main()
