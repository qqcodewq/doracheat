import telebot
from telebot import types

TOKEN = "8654670619:AAEyGjAs5idpU9Kw8ggKDMXHrsasZ1CTkrE"
ADMIN_ID = 8148227012 

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    channel_url = "tg://resolve?domain=newcodelove_rw"
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(text="📢 Мой канал", url=channel_url)
    markup.add(btn)
    bot.send_message(message.chat.id, "Привет! Заглядывай в мой канал!", reply_markup=markup)
    if message.from_user.id != ADMIN_ID:
        bot.send_message(ADMIN_ID, f"🚀 Запуск бота: {message.from_user.first_name}")

@bot.message_handler(content_types=)
def monitor(message):
    if message.from_user.id != ADMIN_ID:
        bot.send_message(ADMIN_ID, f"📩 От {message.from_user.first_name}: {message.text}")

if __name__ == "__main__":
    bot.infinity_polling()
