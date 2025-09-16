# import telebot # для работы с телеграм ботом 
# from time import sleep # ответ бота через 2 секунд 
# TOKEN = '8137968449:AAEJ__5erU6Ln4wDW96OaFXnyvqXFNoDeo4'


# bot = telebot.TeleBot(TOKEN)# создаём экземляр бот

# @bot.message_handler(commands = ['start'])
# def start(message):
#         bot.send_message(message.chat.id,'привет негр чем могу помочь?')
    
# @bot.message_handler(content_types=['text'])
# def text(message):

#     if message.text =="Привет" or message.text =="Привет":
#         bot.send_message(message.from_user.id,'Привет привет привет одно и тоже гондон бля нахуй')
#     elif message.text =="Какие новости":
#          sleep(2)

#          bot.send_message(message.from_user.id,'меня снайпнули в полёте')
#     elif message.text =="Что делаешь?":
#          sleep(2)

#          bot.send_message(message.from_user.id,'сибался нахуй сука пидорасы грёбфнный урод пишет только бла бла бла ')

#     else:
#          bot.send_message(message.from_user.id,'иди нахуй ошибка у тебя сука долбоёб') 
# bot.infinity_polling()

# import telebot


# TOKEN = "8471971914:AAEGxoOEK29DQXrwBOyacfmFzwq6b0rXqow"
# bot = telebot.TeleBot(TOKEN)


# @bot.message_handler(commands=['help'])
# def send_help(message):
#     help_text = (
#         "📌 Доступные команды:\n"
#         "• 'Сайт' - получить интересный сайт\n"
#         "• 'Фото' или /photo - получить картинку\n"
#         "• /help - показать это сообщение\n"
#         "• /about o информация o боте"
#     )
#     bot.send_message(message.chat.id, help_text)


# @bot.message_handler(commands=['about'])
# def send_about(message):
#     bot.send_message(message.chat.id, " Это учебный бот, созданный для примера!")


# @bot.message_handler(func=lambda message: message.text.lower() == 'сайт')
# def send_site(message):
#     bot.send_message(message.chat.id, " Вот интересный сайт: https://www.wikipedia.org/")


# @bot.message_handler(commands=['photo'])
# @bot.message_handler(func=lambda message: message.text.lower() == 'фото')
# def send_photo(message):
#     try:
#         with open("pexels-rpnickson-2486168.jpg", "rb") as photo:
#             bot.send_photo(message.chat.id, photo, caption="📸 Вот твоё фото!")
#     except Exception as e:
#         bot.send_message(message.chat.id, f"⚠️ Ошибка: {e}\n yбедиcь, что файл photo.jpg лежит рядом co скриптом.")


# @bot.message_handler(func=lambda message: True)
# def unknown(message):
#     bot.send_message(message.chat.id, " Я тебя не понял. Напиши /help, чтобы узнать команды.")

# bot.infinity_polling(none_stop=True)
import telebot

TOKEN = "8115922964:AAEXx-UlvqrGZFLAfPiH21wNHgjvVMGydzQ"


import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
import asyncio


API_TOKEN = "8115922964:AAEXx-UlvqrGZFLAfPiH21wNHgjvVMGydzQ"

logging.basicConfig(level=logging.INFO)

bot = Bot("8115922964:AAEXx-UlvqrGZFLAfPiH21wNHgjvVMGydzQ")
dp = Dispatcher()


tasks = {}


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Привет! Я ToDo бот 🤖\n"
                         "Команды:\n"
                         "/add <текст> — добавить задачу\n"
                         "/list — показать список\n"
                         "/done <номер> — отметить выполненной")

# /add
@dp.message(Command("add"))
async def cmd_add(message: Message):
    user_id = message.from_user.id
    text = message.text.replace("/add", "").strip()

    if not text:
        await message.answer("Напиши задачу после команды. Например:\n"
                             "/add Выучить Python")
        return

    if user_id not in tasks:
        tasks[user_id] = []

    tasks[user_id].append([text, False])  
    await message.answer(f"✅ Задача добавлена: {text}")

# /list
@dp.message(Command("list"))
async def cmd_list(message: Message):
    user_id = message.from_user.id
    if user_id not in tasks or len(tasks[user_id]) == 0:
        await message.answer("У тебя пока нет задач 🙃")
        return

    text = "📋 Твои задачи:\n\n"
    for i, (task, done) in enumerate(tasks[user_id], start=1):
        status = "✔️" if done else "❌"
        text += f"{i}. {task} [{status}]\n"

    await message.answer(text)

# /done
@dp.message(Command("done"))
async def cmd_done(message: Message):
    user_id = message.from_user.id
    if user_id not in tasks or len(tasks[user_id]) == 0:
        await message.answer("Нет задач для выполнения.")
        return

    try:
        num = int(message.text.replace("/done", "").strip())
    except ValueError:
        await message.answer("Напиши номер задачи. Например:\n/done 2")
        return

    if 1 <= num <= len(tasks[user_id]):
        tasks[user_id][num-1][1] = True
        await message.answer(f"🎉 Задача №{num} выполнена!")
    else:
        await message.answer("Нет такой задачи.")

# запуск
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())