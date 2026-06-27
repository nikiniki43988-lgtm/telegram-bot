from telegram import Update
from telegram.ext import ContextTypes

enabled_groups = set()


async def check_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if chat_id not in enabled_groups:
        return

    if not update.message:
        return

    if not update.message.text:
        return

    text = update.message.text.lower()

    if (
        "http://" in text
        or "https://" in text
        or "t.me/" in text
        or "telegram.me/" in text
        or "www." in text
    ):
        try:
            await update.message.delete()
        except:
            pass