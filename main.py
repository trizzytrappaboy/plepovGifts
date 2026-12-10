
import os
import asyncio
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"].rstrip("/")
PORT = int(os.environ.get("PORT", 10000))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Добро пожаловать в plepovGifts!\n\n"
        "Отправь ссылку на Telegram Gift."
    )


async def handle_gift(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "t.me/" not in url:
        await update.message.reply_text(
            "Отправь корректную ссылку на Telegram Gift."
        )
        return

    await update.message.reply_text(
        "🎁 TELEGRAM GIFT\n\n"
        f"{url}\n\n"
        "Статус: DEMO\n"
        "Это демонстрационный оффер."
    )


def main():
    asyncio.set_event_loop(asyncio.new_event_loop())

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_gift)
    )

    application.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path="telegram",
        webhook_url=f"{WEBHOOK_URL}/telegram",
        allowed_updates=Update.ALL_TYPES
    )


if __name__ == "__main__":
    main()
