
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 Добро пожаловать в STAND OUT | STOCK!\n\n"
        "Я буду помогать отслеживать сток семян.\n\n"
        "Команды:\n"
        "/stock — текущий сток\n"
        "/help — помощь"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Команды бота:\n\n"
        "/start — главное меню\n"
        "/stock — проверить сток\n"
        "/help — помощь"
    )


async def stock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌱 Получение стока пока настраивается.\n"
        "Скоро здесь появится актуальный ассортимент!"
    )


def main():
    if not TOKEN:
        raise ValueError("Не найден BOT_TOKEN!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("stock", stock))

    print("STAND OUT | STOCK запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
