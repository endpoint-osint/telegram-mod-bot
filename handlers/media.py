import random
from telegram import Update
from telegram.ext import ContextTypes

async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Use: /photo <termo>\nEx: /photo natureza")
        return
    termo = " ".join(context.args)
    await update.message.reply_text(f"🔍 Buscando foto de: {termo}...")
    await update.message.reply_text("📸 (funcionalidade de busca de imagens em breve!)")

async def send_sticker(update: Update, context: ContextTypes.DEFAULT_TYPE):
    stickers = [
        "CAACAgIAAxkBAAEBbQVlCM693f5qH8NshVKqDAABcMhC5L0AAhEAA8A2Tx1E13LftjOaYAQ",
        "CAACAgIAAxkBAAEBbQllCO3dHE1dxG4OAhqPmBMRKOFd5gACHQADwDZPHbUSzAAB-2VCBAQ",
        "CAACAgIAAxkBAAEBbQ1lCO4PBbmF3Kj5t2zqxpAEQN5y7QACIQADwDZPHQkxFN0ouFI2BAQ",
    ]
    await update.message.reply_sticker(random.choice(stickers))

async def send_dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    dados = ["🎲", "🎯", "🏀", "⚽", "🎰", "🎳"]
    emoji = random.choice(dados)
    msg = await context.bot.send_dice(chat_id=update.effective_chat.id, emoji=emoji)
    valor = msg.dice.value
    await update.message.reply_text(f"Resultado: {valor}!")
