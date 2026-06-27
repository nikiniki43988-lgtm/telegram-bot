from handlers.panel import register as register_panel
from handlers.admin import register

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from config import TOKEN
from database import setup
from antilink import check_link


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛡 GuardianX فعال شد.\n"
        "ربات آماده مدیریت گروه است."
    )


def main():
    setup()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            check_link
        )
    )

    register(app)
    register_panel(app)

    print("GuardianX Started...")

    
    app.run_polling()


if __name__ == "__main__":
    main()