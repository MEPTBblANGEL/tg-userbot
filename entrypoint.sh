#!/bin/sh
mkdir -p /data

if [ -f /app/tg_userbot.session ]; then
    cp -n /app/tg_userbot.session /data/tg_userbot.session 2>/dev/null || true
    cp -n /app/tg_userbot.session-journal /data/tg_userbot.session-journal 2>/dev/null || true
fi

while true; do
    python main.py
    sleep 10
done
