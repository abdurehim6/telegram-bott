from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# ─── PASTE YOUR TOKEN HERE ───
TOKEN = "YOUR_BOT_TOKEN_HERE"

# ─── KEYWORD AUTO-REPLIES ───
# Add or edit keywords and their replies here
KEYWORD_REPLIES = {
    "price": "💰 Our pricing starts at $X. Visit our website for full details!",
    "hours": "🕐 We're open Monday–Friday, 9 AM to 6 PM.",
    "contact": "📞 You can reach us at: support@yourbusiness.com",
    "location": "📍 We're located at: Your Address Here.",
    "help": "❓ Type /help to see all available commands.",
}

# ─── /start COMMAND ───
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💰 Pricing", callback_data="price"),
         InlineKeyboardButton("🕐 Hours", callback_data="hours")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact"),
         InlineKeyboardButton("📍 Location", callback_data="location")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 Welcome! I'm here to help you.\nChoose an option below or just type your question:",
        reply_markup=reply_markup
    )

# ─── /help COMMAND ───
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 *Here's what I can do:*\n\n"
        "• /start — Show the main menu\n"
        "• /help — Show this help message\n\n"
        "💬 Or just type a keyword like:\n"
        "_price, hours, contact, location_",
        parse_mode="Markdown"
    )

# ─── BUTTON PRESS HANDLER ───
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    key = query.data
    reply = KEYWORD_REPLIES.get(key, "Sorry, I don't have info on that yet.")
    await query.edit_message_text(text=reply)

# ─── KEYWORD AUTO-REPLY HANDLER ───
async def keyword_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    for keyword, reply in KEYWORD_REPLIES.items():
        if keyword in text:
            await update.message.reply_text(reply)
            return
    # Default fallback if no keyword matched
    await update.message.reply_text(
        "🤔 I didn't understand that. Type /help to see what I can do!"
    )

# ─── MAIN ───
def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, keyword_reply))
    print("✅ Bot is running... Press Ctrl+C to stop.")
    app.run_polling()

if __name__ == "__main__":
    main()