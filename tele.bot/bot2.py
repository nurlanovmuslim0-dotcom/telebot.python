import telebot
TOKEN = '8262257999:AAHKs5mg1U1AlY2V31K3udvaO-VFXLYDbx8'
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands={'start'})
def send_welkome(message):
    #  Создание клавиатуры с кнопками 
    Keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    button1 = telebot.types.KeyboardButton('gucci') #1
    button2 = telebot.types.KeyboardButton('perfume') #2
    button3 = telebot.types.KeyboardButton('Video-Nike') #3
    button4 = telebot.types.KeyboardButton('Help') #4
    button5 = telebot.types.KeyboardButton('Audio') #5 Audio save
    Keyboard.add(button1,button2,button3,button4,button5)

    # отправка приветствонного сообшение с клавиратурой
    bot.send_message(message.chat.id, "welkome to my shopping bot!", reply_markup=Keyboard)


# Обработчик нажатия на кнопку "gucci"
@bot.message_handler(func=lambda message: message.text == 'gucci')

@bot.message_handler(commands={'start'})
def send_welkome(message):
    #  Создание клавиатуры с кнопками 
    Keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    button1 = telebot.types.KeyboardButton('gucci') #1
    button2 = telebot.types.KeyboardButton('perfume') #2
    button3 = telebot.types.KeyboardButton('Video-Nike') #3
    button4 = telebot.types.KeyboardButton('Help') #4
    button5 = telebot.types.KeyboardButton('Audio') #5 Audio save
    Keyboard.add(button1,button2,button3,button4,button5)

    # отправка приветствонного сообшение с клавиратурой
    bot.send_message(message.chat.id, "welkome to my shopping bot!", reply_markup=Keyboard)

# Обработчик нажатия на кнопку "gucci"
@bot.message_handler(func=lambda message: message.text == 'gucci')
def send_nike(message):
    # Отправка изображения
    with open('png-transparent-chanel-logo-brand-gucci-logo-text-trademark-fashion-thumbnail.png', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="This is the first shirt. Nice!")

@bot.message_handler(func=lambda message: message.text == 'perfume')
def send_nike(message):
    # Отправка изображения
    with open('pexels-rpnickson-2486168.jpg', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="это хороший фото")

# Обработчик нажатия на кнопку "Video-Nike"
@bot.message_handler(func=lambda message: message.text == 'Video-Nike')
def send_video_nike(message):
    # Отправка видео
    with open('14170274_1920_1080_24fps.mp4', 'rb') as vid:
        bot.send_video(message.chat.id, vid, caption="Это видео.")

# Обработчик нажатия на кнопку "Help"
@bot.message_handler(func=lambda message: message.text == 'Help')
def send_help(message):
    # Отправка сообщения со справкой
    bot.send_message(message.chat.id, "Это справочное сообщение. Введите /start для начала работы с ботом.")

# Обработчик нажатия на кнопку "Audio"
@bot.message_handler(func=lambda message: message.text == 'Audio')
def send_audio(message):
    # Отправка аудиосообщения
    with open('energetic-background-for-happy-moments-30s-248827.mp3', 'rb') as audio:
        bot.send_voice(message.chat.id, audio, caption="Это аудиосообщение.")

# Запуск бота
bot.polling()
