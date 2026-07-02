import random
from telegram import Update
from telegram.ext import ContextTypes

RESPOSTAS = [
    "Entendi! 👍",
    "Boa pergunta!",
    "Interessante...",
    "Fala mais sobre isso!",
    "😂😂😂",
    "Legal!",
    "Sim, concordo!",
    "Pode crer!",
    "Sério? Conta mais!",
    "Hmm, nunca pensei nisso.",
]

STICKERS = [
    "CAACAgIAAxkBAAEBbQVlCM693f5qH8NshVKqDAABcMhC5L0AAhEAA8A2Tx1E13LftjOaYAQ",
    "CAACAgIAAxkBAAEBbQllCO3dHE1dxG4OAhqPmBMRKOFd5gACHQADwDZPHbUSzAAB-2VCBAQ",
    "CAACAgIAAxkBAAEBbQ1lCO4PBbmF3Kj5t2zqxpAEQN5y7QACIQADwDZPHQkxFN0ouFI2BAQ",
]

FOTOS = [
    "AgACAgIAAxkBAAEBbRFlCO4rDtK4afSJfYAAgTjN7r7U2QACpN4xG1I7oUm6kPUGNRKfpAEAAwIAA3kAAy0E",
    "AgACAgIAAxkBAAEBbRVlCO4sXG5o_q3_aCgD7NCNPJcZjQACy94xG1I7oUl4k3zX22b1OQAEAAIAA3kAAy0E",
]

ANIMAIS = ["gato", "cachorro", "pássaro", "peixe", "coelho", "hamster"]
SAUDACOES = ["bom dia", "boa tarde", "boa noite", "olá", "oie", "fala", "opa"]

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    texto = update.message.text.lower()
    chat = update.effective_chat

    if chat.type == "private":
        return

    if any(s in texto for s in SAUDACOES):
        respostas_saudacao = [
            f"Olá {update.message.from_user.first_name}! Como vai? 😊",
            f"Fala aí {update.message.from_user.first_name}! 👋",
            f"Opa! Tudo bem? 🙌",
        ]
        await update.message.reply_text(random.choice(respostas_saudacao))
        return

    if any(a in texto for a in ANIMAIS):
        await update.message.reply_sticker(random.choice(STICKERS))
        return

    if random.random() < 0.3:
        await update.message.reply_text(random.choice(RESPOSTAS))
