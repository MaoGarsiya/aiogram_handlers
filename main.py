import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import TOKEN
from handlers import router


async def main():
    if TOKEN is None:
        print("Не найден токен! Создай файл .env и впиши BOT_TOKEN=...")
        return

    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
