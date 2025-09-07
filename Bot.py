from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import logging

# आपका टेलीग्राम यूजर ID यहाँ डालें (आपका यूजर ID)
AUTHORIZED_USER_ID =  @praveenbaghel718 # इसे अपना असली Telegram यूजर ID डालें

# आपका बॉट टोकन यहाँ डालें
BOT_TOKEN = '7084255133:AAFFcAEygbsbJDRNtcjoWa4lvDyuQbfjAtw.'

# लॉगिंग सेटअप (ऐसा करने से बॉट की समस्याओं को पहचानना आसान होता है)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def start(update: Update, context: CallbackContext):
    if update.effective_user.id != AUTHORIZED_USER_ID:
        update.message.reply_text("आप इस बॉट का उपयोग करने के लिए अधिकृत नहीं हैं।")
        return
    update.message.reply_text("नमस्ते @praveenbaghel718! आप इस प्राइवेट बॉट का उपयोग कर रहे हैं।")

def handle_message(update: Update, context: CallbackContext):
    if update.effective_user.id != AUTHORIZED_USER_ID:
        update.message.reply_text("आप इस बॉट का उपयोग करने के लिए अधिकृत नहीं हैं।")
        return
    # यहाँ आप आगे फाइल या टेक्स्ट कंटेंट प्रोसेस कर सकते हैं
    update.message.reply_text("आपका संदेश प्राप्त हो गया!")

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(MessageHandler(Filters.text | Filters.document, handle_message))

    updater.start_polling()
    updater.idle()


if __name__ == '__main__':
    main()
