import asyncio
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config import BOT_TOKEN
from handlers.moderation import (
    ban, unban, kick, mute, unmute,
    warn_user, clear, welcome, goodbye
)
from handlers.info import start, help_command, user_info, chat_id_info, whois

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Moderação
    app.add_handler(CommandHandler("ban", ban))
    app.add_handler(CommandHandler("unban", unban))
    app.add_handler(CommandHandler("kick", kick))
    app.add_handler(CommandHandler("mute", mute))
    app.add_handler(CommandHandler("unmute", unmute))
    app.add_handler(CommandHandler("warn", warn_user))
    app.add_handler(CommandHandler("clear", clear))

    # Informações
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", user_info))
    app.add_handler(CommandHandler("id", chat_id_info))
    app.add_handler(CommandHandler("whois", whois))

    # Boas-vindas e saída
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))
    app.add_handler(MessageHandler(filters.StatusUpdate.LEFT_CHAT_MEMBER, goodbye))

    logger.info("Bot iniciado!")
    app.run_polling(allowed_updates=["message", "chat_member"])

if __name__ == "__main__":
    main()
