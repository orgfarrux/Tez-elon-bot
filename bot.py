from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

TOKEN = "8636675520:AAGkidJsXO3opkfGcdDXSIi0EFdlTJC_rOw"
ADMIN_ID = 8489591002
CHANNEL_ID = "@tezkor_elon_uz"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📢 E'lon yuboring:\n"
        "Mahsulot: telefon\n"
        "Narxi: 1 000 000"
    )

async def receive_ad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    username = f"@{user.username}" if user.username else "username yo'q"

    text = update.message.text

    elon = f"📢 YANGI E'LON\n\n{text}\n\n👤 {username}"

    context.bot_data["last_ad"] = elon

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("✅ Tasdiqlash", callback_data="ok"),
            InlineKeyboardButton("❌ Rad etish", callback_data="no")
        ]
    ])

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=elon,
        reply_markup=keyboard
    )

    await update.message.reply_text("✅ E'lon yuborildi!")

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    elon = context.bot_data.get("last_ad", "")

    if query.data == "ok":
        await context.bot.send_message(chat_id=CHANNEL_ID, text=elon)
        await query.edit_message_text("✅ Kanalga joylandi!")
    else:
        await query.edit_message_text("❌ Rad etildi!")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_ad))
app.add_handler(CallbackQueryHandler(button))

print("Bot ishga tushdi...")
app.run_polling()
