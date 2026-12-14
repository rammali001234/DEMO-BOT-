
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8774043023:AAH_fGXTz8AClJ9stt8ihDs28I7akoFLexw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! Welcome to my bot.\n/help - Help menu"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛠 HELP MENU\n\n"
        "/start - Start the bot\n"
        "/help - Show help menu\n\n"
        "Need help? Contact Admin."
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))

print("Bot is running...")
app.run_polling()
