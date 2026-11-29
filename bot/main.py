import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from bot.handlers import start, menu, create


async def main():
    load_dotenv()

    token = os.getenv("BOT_TOKEN")

    if not token or token == "token":
        raise RuntimeError(
            "BOT_TOKEN не указан в файле .env"
        )

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(menu.router)
    dp.include_router(create.router)
    print("SlideMaker AI запущен!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
