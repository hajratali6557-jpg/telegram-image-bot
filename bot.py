from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from urllib.parse import quote

BOT_TOKEN = "8820271863:AAGMNJCxd08wMgdEU2rhHy_Dw_6c6jIK09o"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Prompt bhejo.\nExample: A cyberpunk cat")

async def generate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    prompt = update.message.text

    await update.message.reply_text("🎨 Generating image...")

    image_url = f"https://image.pollinations.ai/prompt/{quote(prompt)}"

    await update.message.reply_photo(photo=image_url)

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, generate))

print("Bot Started...")
app.run_polling()