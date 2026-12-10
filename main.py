
import os
import io
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from PIL import Image, ImageDraw, ImageFont

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Добро пожаловать в plepovGifts!\n\n"
        "Отправь ссылку на Telegram Gift, чтобы создать DEMO-оффер."
    )

async def gift(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "t.me/" not in url:
        await update.message.reply_text("Отправь корректную ссылку Telegram Gift.")
        return

    await update.message.reply_text(
        "🎁 Ссылка получена!\n\n"
        f"{url}\n\n"
        "Это демонстрация, а не реальное предложение."
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, gift))
    app.run_polling()

if __name__ == "__main__":
    main()
