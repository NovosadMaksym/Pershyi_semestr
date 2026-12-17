import os
import telebot
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env/echo_bot_token")
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(content_types=["text"])
def repeat_all_messages(message):
    try:
        bot.send_message(message.chat.id, message.text)
    except ApiTelegramException as error:
        print(f"Помилка. Код помилки: {error.error_code}")


if __name__ == '__main__':
    bot.infinity_polling()
