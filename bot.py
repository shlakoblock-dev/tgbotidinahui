from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8896967270:AAEOHT4Rw6drKSUZw1zKcIgOXS2Z72Fd4ww"
MY_USERNAME = "shlakoblockGMD"   # без @
MY_ID = 6905341493

async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.business_message
    if not msg or not msg.text or msg.from_user.id == MY_ID:
        return
    mentioned = f"@{MY_USERNAME.lower()}" in msg.text.lower()
    replied_to_me = (
        msg.reply_to_message is not None
        and msg.reply_to_message.from_user is not None
        and msg.reply_to_message.from_user.id == MY_ID
    )
    if not (mentioned or replied_to_me):
        return
    await context.bot.send_message(
        chat_id=msg.chat.id,
        text="иди нахуй",
        business_connection_id=msg.business_connection_id,
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.UpdateType.BUSINESS_MESSAGE, on_message))
    app.run_polling(allowed_updates=["business_message"])

if __name__ == "__main__":
    main()
