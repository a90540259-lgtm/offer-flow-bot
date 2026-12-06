import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎁 Оферы")],
        [KeyboardButton(text="🔍 Проверка")],
        [KeyboardButton(text="📋 Информация")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🟣 OFFER FLOW\n\nДобро пожаловать!",
        reply_markup=menu
    )

@dp.message()
async def menu_handler(message: Message):
    if message.text == "🎁 Оферы":
        await message.answer("Здесь будут демонстрационные карточки оферов.")
    elif message.text == "🔍 Проверка":
        await message.answer("Отправь информацию об офере для проверки.")
    elif message.text == "📋 Информация":
        await message.answer("OFFER FLOW — управление и анализ оферов.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
