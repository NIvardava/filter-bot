import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8602440281:AAFVx5FZz81YxYgEw-rinPZEZKGQeuhlbzM"

async def is_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id

    admins = await context.bot.get_chat_administrators(chat_id)
    return user_id in [a.user.id for a in admins]


async def filter_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    text = message.text

    if not text:
        return

    if await is_admin(update, context):
        return

    text_lower = text.lower()

    banned = [
        "сбор", "донат", "перевод", "карта",
        "qiwi", "paypal", "usdt", "btc",
        "http://", "https://", "t.me/"
    ]

    for word in banned:
        if word in text_lower:
            await message.delete()
            return

    if re.search(r"\b\d{16}\b", text) or re.search(r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b", text):
        await message.delete()
        return


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT, filter_messages))

    print("Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()