from telegram import Update
from telegram.ext import ContextTypes
from datetime import datetime

async def user_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = None
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
    elif context.args:
        try:
            user_id = int(context.args[0].strip("@"))
            user = await context.bot.get_chat_member(update.effective_chat.id, user_id)
            user = user.user
        except:
            await update.message.reply_text("Usuário não encontrado.")
            return
    else:
        user = update.effective_user

    if not user:
        return

    photo = await context.bot.get_user_profile_photos(user.id, limit=1)
    photo_url = photo.photos[0][0].file_id if photo.total_count > 0 else "N/A"

    created = datetime.fromtimestamp(user.id >> 42)
    text = (
        f"👤 <b>Informações do Usuário</b>\n\n"
        f"🆔 ID: <code>{user.id}</code>\n"
        f"📛 Nome: {user.full_name}\n"
        f"🔹 Username: @{user.username if user.username else 'N/A'}\n"
        f"🌐 Idioma: {user.language_code if user.language_code else 'N/A'}\n"
        f"🎂 Conta criada: {created.strftime('%d/%m/%Y')}\n"
        f"🤖 Bot: {'Sim' if user.is_bot else 'Não'}\n"
        f"🖼️ Fotos: {photo.total_count if hasattr(photo, 'total_count') else 0}"
    )
    await update.message.reply_text(text, parse_mode="HTML")

async def chat_id_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    msg = update.message

    text = (
        f"💬 <b>Informações do Chat</b>\n\n"
        f"📌 Título: {chat.title if chat.title else 'N/A'}\n"
        f"🆔 Chat ID: <code>{chat.id}</code>\n"
        f"📋 Tipo: {chat.type}\n"
        f"👥 Membros: {chat.get_member_count() if hasattr(chat, 'get_member_count') else 'N/A'}\n\n"
        f"👤 <b>Seu ID:</b> <code>{msg.from_user.id}</code>\n"
        f"📨 Mensagem ID: <code>{msg.message_id}</code>"
    )
    await update.message.reply_text(text, parse_mode="HTML")

async def whois(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await user_info(update, context)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🤖 <b>Bot de Moderação</b>\n\n"
        "<b>Comandos disponíveis:</b>\n\n"
        "🔨 <b>Moderação:</b>\n"
        "/ban [motivo] - Banir usuário (responder)\n"
        "/unban &lt;id&gt; - Desbanir\n"
        "/kick - Expulsar (responder)\n"
        "/mute [minutos] - Mutar (responder)\n"
        "/unmute - Desmutar (responder)\n"
        "/warn [motivo] - Advertir (responder)\n"
        "/clear &lt;n&gt; - Apagar N mensagens\n\n"
        "ℹ️ <b>Informações:</b>\n"
        "/info - Dados do usuário\n"
        "/id - IDs do chat e usuário\n"
        "/whois - Alias para /info\n\n"
        "🎮 <b>Diversão:</b>\n"
        "/sticker - Envia um sticker aleatório\n"
        "/dice - Roda um dado\n"
        "/photo &lt;termo&gt; - Busca uma foto\n\n"
        "💬 O bot também responde automaticamente no grupo!\n\n"
        "❓ /help - Ajuda"
    )
    await update.message.reply_text(text, parse_mode="HTML")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)
