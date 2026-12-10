
import os
import logging
from flask import Flask, request
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")
PORT = int(os.getenv("PORT", 10000))
WEBHOOK_URL = os.getenv("WEBHOOK_URL")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
telegram_app = Application.builder().token(TOKEN).build()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Добро пожаловать в plepovGifts!\n\n"
        "Отправь ссылку на Telegram Gift.\n"
        "Я подготовлю демонстрационную карточку оффера."
    )


async def handle_gift(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "t.me/" not in url:
        await update.message.reply_text(
            "❌ Отправь корректную ссылку Telegram Gift."
        )
        return

    await update.message.reply_text(
        "🎁 TELEGRAM GIFT\n\n"
        f"Ссылка: {url}\n\n"
        "💎 Демонстрационный оффер\n"
        "Статус: DEMO\n"
        "⚠️ Это не реальное предложение и не транзакция."
    )


telegram_app.add_handler(CommandHandler("start", start))
telegram_app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, handle_gift)
)


@app.route("/")
def home():
    return "plepovGifts is running!"


@app.route("/webhook", methods=["POST"])
async def webhook():
    data = request.get_json(force=True)
    update = Update.de_json(data, telegram_app.bot)
    await telegram_app.process_update(update)
    return "OK"


async def setup():
    await telegram_app.initialize()
    await telegram_app.start()
    await telegram_app.bot.set_webhook(
        url=f"{WEBHOOK_URL}/webhook"
    )


if __name__ == "__main__":
    import asyncio

    asyncio.run(setup())
    app.run(host="0.0.0.0", port=PORT)
