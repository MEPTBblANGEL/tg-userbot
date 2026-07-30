#!/bin/sh
if [ -d /data ] && [ -f /app/tg_userbot.session ]; then
    mkdir -p /data
    cp -n /app/tg_userbot.session /data/tg_userbot.session 2>/dev/null || true
    cp -n /app/tg_userbot.session-journal /data/tg_userbot.session-journal 2>/dev/null || true
fi
exec python main.py
