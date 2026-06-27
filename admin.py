from telegram import Update
from telegram.ext import (
    CommandHandler,
    ContextTypes,
)

async def id_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"🆔 Chat ID: {update.effective_chat.id}\n"
        f"👤 User ID: {update.effective_user.id}"
    )

def register(app):
    app.add_handler(CommandHandler("id", id_cmd))