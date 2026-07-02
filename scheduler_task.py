import asyncio
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from telegram import Bot
from config import BOT_TOKEN

CHAT_ID = -1001234567890  # <-- TROQUE PELO ID DO SEU GRUPO

async def send_daily():
    bot = Bot(token=BOT_TOKEN)
    await bot.send_message(
        chat_id=CHAT_ID,
        text="🌅 Bom dia! Tenham um ótimo dia hoje!"
    )
    print("Mensagem automática enviada!")

if __name__ == "__main__":
    asyncio.run(send_daily())
