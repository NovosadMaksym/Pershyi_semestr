import os
import telebot
from dotenv import load_dotenv

load_dotenv(".env/echo_bot_token.")

BOT_TOKEN = getenv("echo_bot_token")

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(content_types=["text"])
def repeat_all_messages(message):
    bot.send_message(message.chat.id, message.text)
