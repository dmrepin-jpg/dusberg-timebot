
from aiogram import Bot, Dispatcher, executor, types
import logging
from datetime import datetime
import os

API_TOKEN = os.getenv("BOT_TOKEN")  # Токен берется из переменной окружения Railway

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

start_times = {}

@dp.message_handler(commands=['start', 'help'])
async def send_welcome(message: types.Message):
    await message.reply("Привет! Используй /начал для начала смены и /закончил для завершения.")

@dp.message_handler(commands=['начал'])
async def cmd_start_shift(message: types.Message):
    user_id = message.from_user.id
    start_time = datetime.now()
    start_times[user_id] = start_time
    await message.answer(f"Смена начата в {start_time.strftime('%H:%M:%S')}")

@dp.message_handler(commands=['закончил'])
async def cmd_end_shift(message: types.Message):
    user_id = message.from_user.id
    end_time = datetime.now()
    start_time = start_times.get(user_id)

    if start_time is None:
        await message.answer("Сначала используйте /начал")
        return

    duration = end_time - start_time
    minutes = int(duration.total_seconds() // 60)

    if minutes > 510:
        overtime = minutes - 510
        await message.answer(f"Смена завершена в {end_time.strftime('%H:%M:%S')}. Общее время: {minutes} минут. Переработка: {overtime} мин.\nУкажите причину.")
    else:
        await message.answer(f"Смена завершена в {end_time.strftime('%H:%M:%S')}. Общее время: {minutes} минут.")

    del start_times[user_id]

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
