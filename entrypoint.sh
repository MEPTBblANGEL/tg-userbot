#!/bin/sh
mkdir -p /data

if [ -n "$SESSION_B64" ]; then
    echo "$SESSION_B64" | base64 -d > /data/tg_userbot.session
fi

if [ -f /app/tg_userbot.session ]; then
    cp -n /app/tg_userbot.session /data/tg_userbot.session 2>/dev/null || true
fi

cd /data

while true; do
    python /app/main.py
    sleep 10
done
