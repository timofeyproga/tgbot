import telebot

bot = telebot.TeleBot('8523141065:AAEa45h-9b3GxkWHfg3gB_T_vCeeH1aQeEY')

@bot.message_handler(content_types=['text'])
def revesr(message):
    bot.send_message(message.chat.id, message.text)

@bot.message_handler(content_types=['video','photo','audio','sticker'])
def dontknow(message):
    bot.send_message(message.chat.id, 'Сорян такое не воспримаю😥')

bot.polling(none_stop=True)