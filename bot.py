import telebot
from logic2 import generate_and_save_image
from config import *
import os


bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, я бот, который генерирует картинки.  
Чтобы сгенерировать изображение, напиши:  
/generate твой_запрос\
""")


@bot.message_handler(commands=['generate'])
def handle_prompt(message):
    user_prompt = message.text
    bot.send_message(message.chat.id, "Начинаю генерацию изображения.")
    filename = f'image_{message.chat.id}.png'
    result_message = generate_and_save_image(user_prompt, filename)
    with open(filename, 'rb') as photo:
        bot.send_photo(message.chat.id, photo)
    os.remove(filename)

if __name__ == '__main__':
    bot.polling(none_stop=True)