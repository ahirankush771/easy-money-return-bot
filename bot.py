import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# BOT CONFIGURATION
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is not set")

WEBSITE_URL = "https://easy-fund-service.ahirankush771.workers.dev/"


# START COMMAND
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [InlineKeyboardButton("🌐 Visit Website", url=WEBSITE_URL)],
        [
            InlineKeyboardButton("ℹ️ About", callback_data="about"),
            InlineKeyboardButton("❓ Help", callback_data="help")
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_message = (
        "👋 Yo! Easy Money Double Return mein swagat hai, no cap!\n\n"
            "🚀 Aaj hi try karo aur apna return seedha 2x flex karo!\n\n"
            "💰 Smart move khelo aur apna bag grow hote dekho.\n\n"
            "Available Offers🎉🎉🎉💵\n\n"
            "TASK 1\n\n"
            "1.➡️ ₹200 lagao aur 5 min mein ₹600 uthao💵🎉🎉( POPULAR🎉)\n\n"
            "TASK 2\n\n"
            "2.➡️ ₹1000 lagao aur ₹2000 pao💵🎉\n\n"
            "TASK 3\n\n"
            "3.➡️ ₹5000 lagao aur ₹10000 pao💵🎉\n\n"
            "TASK 4\n\n"
            "4.➡️ ₹10000 lagao aur ₹20000 pao💵🎉\n\n"
            "Neeche wale buttons or link pe tap karke Payment kare👇👇👇.\n\n"
            "PAYMENT LINK:\n\n"
            "🔗🖇️https://easy-fund-service.ahirankush771.workers.dev/\n\n"
            "👉Payment success ke baad UTR Number provide karke verify karein.\n\n"
            "👉Payment verify hone ke baad aapka paisa 5 min mein double ho jayega.\n\n"
            "👉Jis account se aapne payment kiya hai wahi account mein paisa wapas hoga.\n\n"
            "👉payment verify hone ke baad aapko confirmation message milega.\n\n"
            "❤️50K+ Happy Users Worldwide, pure vibe\n\n"
            "-----------------------------------------------------------\n\n"
       
    )
# Sending welcome message with photo and buttons
    with open("welcome.png", "rb") as photo:
        await update.message.reply_photo(
            photo=photo,
            caption=welcome_message,
            reply_markup=reply_markup
        )

#Send Video proof
    with open("intro.MP4", "rb") as video:
        await update.message.reply_video(
           video=video,
           caption="🎬 Proof of 200% Money Back Guarantee. for more info! contact us 👉🔗@cybersecurity_expert771"
    )
# HELP COMMAND
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    help_text = (
        "🤖 Easy Money Double Return - Help\n\n"
        "Available Commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show commands\n"
        "/about - About the bot\n\n"
        "🌐 Website:\n"
        f"{WEBSITE_URL}"
    )

    await update.message.reply_text(help_text)


# ABOUT COMMAND
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):

    about_text = (
        "🤖 About Easy Money Double Return\n\n"
        "A Easy Money Investment Service\n\n"
        "❤️50K + Happy Users Worldwide\n\n"
        "👨‍💻 Developer: Ankush Kumar\n"
        "💻 Language: Python\n"
        "🌐 Website: " + WEBSITE_URL
    )

    await update.message.reply_text(about_text)


# BUTTON HANDLER
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    if query.data == "about":
        await query.message.reply_text(
            "🤖 Easy Money Double Return\n\n"
            "A Easy Money Investment Service developed using Python."
        )

    elif query.data == "help":
        await query.message.reply_text(
            "❓ Commands:\n\n"
            "/start - Start bot\n"
            "/help - Help\n"
            "/about - About bot"
        )


# MAIN FUNCTION
def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))

    from telegram.ext import CallbackQueryHandler

    app.add_handler(CallbackQueryHandler(button_handler))

    print("Easy Money Double Return is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
