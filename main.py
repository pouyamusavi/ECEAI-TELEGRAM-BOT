import os
import logging
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from openai import OpenAI

TELEGRAM_TOKEN = os.getenv("8362836681:AAE_nsUjUXporhf8v8XkL4LeuAyHAKu8rOI")
GEMINI_API_KEY = os.getenv("AIzaSyB3uniYjCS-Klql-ej4Jhu42xee5Lcb9MA")

# راه‌اندازی لاگر
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()

def start(update, context):
    update.message.reply_text("سلام! من ربات هوش مصنوعی هستم. سوالت در مورد مهندسی برق کنترل رو بپرس.")

def handle_message(update, context):
    question = update.message.text
    response = ask_gemini(question)
    update.message.reply_text(response)

def ask_gemini(question):
    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-pro")
    chat = model.start_chat()
    response = chat.send_message(question)
    return response.text

def main():
    updater = Updater(TELEGRAM_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
