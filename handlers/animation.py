import asyncio
from telethon import events
from telethon.errors import FloodWaitError

_auto_animate: dict[int, bool] = {}
CURSOR = "|"


def register(client):
    @client.on(events.NewMessage(pattern=r'^сссс$', outgoing=True))
    async def toggle_handler(event):
        chat_id = event.chat_id
        state = _auto_animate.get(chat_id, False)
        _auto_animate[chat_id] = not state
        status = "включён 🟢" if not state else "выключен 🔴"
        await event.edit(f"✏️ Авто-анимация {status}")
        await asyncio.sleep(2)
        await event.edit("\u200B")

    @client.on(events.NewMessage(pattern=r'^(?:sss|ссс)\s+(.+)$', outgoing=True))
    async def animation_handler(event):
        text = event.pattern_match.group(1)
        if not text or len(text) > 4096:
            return
        await _animate(event.message, text)

    @client.on(events.NewMessage(outgoing=True))
    async def auto_animate_handler(event):
        chat_id = event.chat_id
        if not _auto_animate.get(chat_id, False):
            return

        text = event.message.text or ""
        if not text or len(text) <= 1 or len(text) > 4096:
            return
        if text.startswith(("sss", "ссс", "сссс", "mute", "unmute", "spam", "mon", "/")):
            return

        await _animate(event.message, text)


async def _animate(msg, text: str):
    first_char = text[0]
    await msg.edit(first_char + CURSOR)

    delay = 0.08
    for i in range(1, len(text)):
        await asyncio.sleep(delay)
        try:
            await msg.edit(text[: i + 1] + CURSOR)
        except FloodWaitError as e:
            delay = e.seconds
        except Exception:
            pass

    await asyncio.sleep(delay)
    await msg.edit(text)
