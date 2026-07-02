import asyncio
import sys
from telegram import Bot
from config import BOT_TOKEN

async def set_webhook(url: str):
    bot = Bot(token=BOT_TOKEN)
    await bot.set_webhook(url=url)
    info = await bot.get_webhook_info()
    print(f"Webhook configurado para: {info.url}")
    print(f"Pending updates: {info.pending_update_count}")
    print(f"Erros: {'Sim' if info.has_custom_certificate else 'Não'}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python setup_webhook.py https://SEU_USER.pythonanywhere.com/webhook")
        sys.exit(1)
    asyncio.run(set_webhook(sys.argv[1]))
