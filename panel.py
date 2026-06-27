from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from telegram.ext import (
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

import antilink


async def panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛡 ضد لینک", callback_data="antilink")],
        [InlineKeyboardButton("🚫 ضد اسپم", callback_data="antispam")],
        [InlineKeyboardButton("👋 خوش آمدگویی", callback_data="welcome")],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "⚙️ پنل مدیریت",
        reply_markup=reply_markup
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "antilink":
        chat_id = update.effective_chat.id

        if chat_id in antilink.enabled_groups:
            antilink.enabled_groups.remove(chat_id)
            await query.edit_message_text("❌ ضد لینک خاموش شد.")
        else:
            antilink.enabled_groups.add(chat_id)
            await query.edit_message_text("✅ ضد لینک روشن شد.")

    elif query.data == "antispam":
        await query.edit_message_text("🚫 ضد اسپم فعال شد.")

    elif query.data == "welcome":
        await query.edit_message_text("👋 خوش آمدگویی فعال شد.")


def register(app):
    app.add_handler(CommandHandler("panel", panel))
    app.add_handler(CallbackQueryHandler(buttons))