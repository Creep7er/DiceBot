import asyncio
import random
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
import logging
import sys
from dotenv import load_dotenv
import os

# Загружаем переменные окружения
load_dotenv()

# Конфигурация из переменных окружения
TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


async def get_random_number(max_value: int) -> int:
    await asyncio.sleep(0.1)
    result = random.randint(1, max_value)
    return result

@dp.message(Command("start"))
async def handle_random_command(message: Message):

    await message.reply("Привет! Я бот для ваших ДнД игр!\nМой автор - @Creep7erBlog")
        
@dp.message()
async def handle_all_messages(message: Message):
    """Обработчик всех сообщений, который ищет команды /dN"""
    text = message.text.strip()
    
    if text and text.startswith("/d"):
        # Это команда типа /dN
        try:
            # Извлекаем число после /d
            number_str = text[2:]  # Убираем "/d"
            
            if not number_str:  # Если просто "/d" без числа
                await message.reply("Укажите количество граней! Например: /d20")
                return
                
            # Проверяем, есть ли пробел после команды (например "/d 20")
            if number_str[0].isdigit():
                # Формат "/d20"
                sides_str = number_str
            else:
                # Формат "/d 20" - берем следующий аргумент
                parts = text.split()
                if len(parts) < 2:
                    await message.reply("Укажите количество граней! Например: /d20 или /d 20")
                    return
                sides_str = parts[1]
            
            sides = int(sides_str)
            
            if sides < 2:
                await message.reply("Количество граней должно быть не меньше 2!")
                return
                
            # Генерируем случайное число
            random_number = await get_random_number(sides)
            await message.reply(f"🎲 d{sides}: выпало **{random_number}**", parse_mode="Markdown")
            
        except ValueError:
            await message.reply("Используйте команду в формате: /dN где N - число\nНапример: /d20, /d100, /d6")
        except Exception as e:
            await message.reply(f"Произошла ошибка: {str(e)}")

# Пример вызова функции
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())

