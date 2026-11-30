import os, sys, logging, asyncio
from aiogram import Bot, Dispatcher, types


# connect routers
from handlers.start import start_router
from handlers.search_music import search_music_yt

from dotenv import load_dotenv

# Загружаем переменные
load_dotenv()

bot_token = os.getenv("BOT_TOKEN")

dp = Dispatcher()

dp.include_routers(start_router, search_music_yt)

async def main() -> None:

    bot = Bot(token=bot_token)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())