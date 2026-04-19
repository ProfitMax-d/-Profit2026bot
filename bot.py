import telebot

TOKEN = "8707019763:AAGxW6l8NkDmLnEMVRh8Nwosf7tOO-dT_wk"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привіт! Я працюю 🚀")

bot.polling()
