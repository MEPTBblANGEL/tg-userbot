import asyncio
from telethon import events

from utils import parse_duration
from state import mute_state


def register(client):
    @client.on(events.NewMessage(pattern=r'^unmute$', outgoing=True))
    async def unmute_handler(event):
        if not event.is_private:
            return
        await mute_state.remove(event.chat_id)
        await event.edit("🔊 Мут снят")

    @client.on(events.NewMessage(pattern=r'^mute\s+(.+)$', outgoing=True))
    async def mute_handler(event):
        if not event.is_private:
            await event.edit("Мут работает только в личных чатах")
            return

        duration_str = event.pattern_match.group(1)
        duration_sec = parse_duration(duration_str)

        if duration_sec is None:
            await event.edit("Неверный формат. Пример: mute 10m, mute 30s, mute 2h")
            return

        await mute_state.set(event.chat_id, duration_sec)
        await event.edit(f"🔇 Вы в мьюте на {duration_str}")

    @client.on(events.NewMessage(incoming=True))
    async def auto_delete_handler(event):
        if not event.is_private:
            return
        if not await mute_state.is_muted(event.chat_id):
            return

        try:
            await event.delete()
        except Exception:
            pass
