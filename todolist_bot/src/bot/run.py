
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram_dialog import setup_dialogs

from bot.routers import router


async def main() -> None:
    BOT_TOKEN = "8373556106:AAE1QM7OFU6-8CgTueLT8yIjE43fbEUojdE"
    if not BOT_TOKEN:
        raise ValueError("Переменная BOT_TOKEN не определена.")

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    await bot.delete_webhook(drop_pending_updates=True)

    dp = Dispatcher(storage=MemoryStorage())
    dp.include_routers(router)
    setup_dialogs(dp)
 
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
