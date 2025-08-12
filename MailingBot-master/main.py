import logging
import asyncio

from func.db_func import create_table, delete_table
from handlers import *
from config import (BOT_TOKEN, LOG_LEVEL, LOG_FORMAT, LOG_FILE, LOG_ENCODING, conn, bot)

logging.basicConfig(filename=LOG_FILE, format=LOG_FORMAT, level=LOG_LEVEL, encoding=LOG_ENCODING)


async def main():
    # delete_table()  # Удаление таблиц только вручную!
    create_table()
    from config import scheduler
    if not scheduler.running:
        scheduler.start()
    await bot.start(bot_token=BOT_TOKEN)
    logging.info(f"🚀 Бот запущен... ")
    await bot.run_until_disconnected()
    # delete_table()  # Удаление таблиц только вручную!
    conn.close()

if __name__ == "__main__":
    asyncio.run(main())
