import asyncio
import logging

from telethon import TelegramClient

from config import API_ID, API_HASH, SESSION_FILE
from handlers import mute, spam, animation, coin

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO,
)


async def main():
    client = TelegramClient(SESSION_FILE, API_ID, API_HASH)

    mute.register(client)
    spam.register(client)
    animation.register(client)
    coin.register(client)

    try:
        await client.start()
    except EOFError:
        logging.warning("Нет сессии. Ожидание...")
        return

    logging.info("Userbot запущен!")

    me = await client.get_me()
    logging.info("Залогинен как: %s %s", me.first_name, me.last_name or "")

    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
