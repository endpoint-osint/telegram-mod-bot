import asyncio
import logging
from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config import BOT_TOKEN
from handlers.moderation import (
    ban, unban, kick, mute, unmute,
    warn_user, clear, welcome, goodbye
)
from handlers.info import start, help_command, user_info, chat_id_info, whois
from handlers.auto import auto_reply
from handlers.media import send_photo, send_sticker, send_dice

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

application = Application.builder().token(BOT_TOKEN).build()

application.add_handler(CommandHandler("ban", ban))
application.add_handler(CommandHandler("unban", unban))
application.add_handler(CommandHandler("kick", kick))
application.add_handler(CommandHandler("mute", mute))
application.add_handler(CommandHandler("unmute", unmute))
application.add_handler(CommandHandler("warn", warn_user))
application.add_handler(CommandHandler("clear", clear))
application.add_handler(CommandHandler("start", start))
application.add_handler(CommandHandler("help", help_command))
application.add_handler(CommandHandler("info", user_info))
application.add_handler(CommandHandler("id", chat_id_info))
application.add_handler(CommandHandler("whois", whois))
application.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
application.add_handler(MessageHandler(filters.StatusUpdate.LEFT_CHAT_MEMBER, goodbye))
application.add_handler(CommandHandler("photo", send_photo))
application.add_handler(CommandHandler("sticker", send_sticker))
application.add_handler(CommandHandler("dice", send_dice))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))

asyncio.run(application.initialize())

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(force=True)
    update = Update.de_json(data, application.bot)
    asyncio.run(application.process_update(update))
    return "OK", 200

@app.route("/")
def index():
    return "Telegram Bot rodando!"
