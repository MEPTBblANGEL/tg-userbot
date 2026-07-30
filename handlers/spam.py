import asyncio
from telethon import events
from telethon.errors import FloodWaitError


def register(client):
    @client.on(events.NewMessage(pattern=r'^spam(\d+)\s+(.+)$', outgoing=True))
    async def spam_handler(event):
        count = int(event.pattern_match.group(1))
        text = event.pattern_match.group(2)

        if count < 1:
            await event.edit("Минимум 1")
            return
        if count > 50:
            await event.edit("Максимум 50")
            return
        if len(text) > 4096:
            await event.edit("Текст слишком длинный")
            return

        await event.edit(text)

        delay = 0.1
        for i in range(count - 1):
            await asyncio.sleep(delay)
            try:
                await event.respond(text)
            except FloodWaitError as e:
                delay = e.seconds
