from telegram import Update, ChatPermissions
from telegram.ext import ContextTypes
from config import WARN_LIMIT

warns = {}

async def _is_admin(update: Update) -> bool:
    if not update.effective_user:
        return False
    try:
        admins = await update.effective_chat.get_administrators()
        return any(a.user.id == update.effective_user.id for a in admins)
    except:
        return True

async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not update.message.reply_to_message:
        await update.message.reply_text("Responda a mensagem do usuário para banir.")
        return
    user = update.message.reply_to_message.from_user
    reason = " ".join(context.args) if context.args else "Não especificada"
    try:
        await update.effective_chat.ban_member(user.id)
        await update.message.reply_text(f"🚫 {user.mention_html()} foi banido.\nMotivo: {reason}")
    except Exception as e:
        await update.message.reply_text(f"Erro ao banir: {e}")

async def unban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not context.args:
        await update.message.reply_text("Use: /unban <user_id>")
        return
    try:
        user_id = int(context.args[0])
        await update.effective_chat.unban_member(user_id)
        await update.message.reply_text(f"✅ Usuário {user_id} desbanido.")
    except Exception as e:
        await update.message.reply_text(f"Erro: {e}")

async def kick(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not update.message.reply_to_message:
        await update.message.reply_text("Responda a mensagem do usuário para expulsar.")
        return
    user = update.message.reply_to_message.from_user
    try:
        await update.effective_chat.ban_member(user.id)
        await update.effective_chat.unban_member(user.id)
        await update.message.reply_text(f"👢 {user.mention_html()} foi expulso.")
    except Exception as e:
        await update.message.reply_text(f"Erro: {e}")

async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not update.message.reply_to_message:
        await update.message.reply_text("Responda a mensagem do usuário para mutar.")
        return
    user = update.message.reply_to_message.from_user
    duration = int(context.args[0]) if context.args and context.args[0].isdigit() else 60
    try:
        until = int(update.message.date.timestamp()) + duration * 60
        permissions = ChatPermissions(can_send_messages=False)
        await update.effective_chat.restrict_member(user.id, permissions, until_date=until)
        await update.message.reply_text(f"🔇 {user.mention_html()} mutado por {duration} minuto(s).")
    except Exception as e:
        await update.message.reply_text(f"Erro: {e}")

async def unmute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not update.message.reply_to_message:
        await update.message.reply_text("Responda a mensagem do usuário para desmutar.")
        return
    user = update.message.reply_to_message.from_user
    try:
        permissions = ChatPermissions(
            can_send_messages=True, can_send_media_messages=True,
            can_send_polls=True, can_send_other_messages=True,
            can_add_web_page_previews=True, can_change_info=True,
            can_invite_users=True, can_pin_messages=True
        )
        await update.effective_chat.restrict_member(user.id, permissions)
        await update.message.reply_text(f"🔊 {user.mention_html()} desmutado.")
    except Exception as e:
        await update.message.reply_text(f"Erro: {e}")

async def warn_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    if not update.message.reply_to_message:
        await update.message.reply_text("Responda a mensagem do usuário para advertir.")
        return
    user = update.message.reply_to_message.from_user
    chat_id = update.effective_chat.id
    reason = " ".join(context.args) if context.args else "Não especificada"

    if chat_id not in warns:
        warns[chat_id] = {}
    if user.id not in warns[chat_id]:
        warns[chat_id][user.id] = 0
    warns[chat_id][user.id] += 1
    current = warns[chat_id][user.id]

    await update.message.reply_text(
        f"⚠️ {user.mention_html()} advertido ({current}/{WARN_LIMIT}).\nMotivo: {reason}"
    )

    if current >= WARN_LIMIT:
        await update.effective_chat.ban_member(user.id)
        await update.message.reply_text(f"🚫 {user.mention_html()} banido por atingir {WARN_LIMIT} advertências.")
        del warns[chat_id][user.id]

async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _is_admin(update):
        return
    amount = int(context.args[0]) + 1 if context.args and context.args[0].isdigit() else 11
    amount = min(amount, 101)
    msg_ids = []
    async for msg in update.effective_chat.iter_messages(limit=amount):
        msg_ids.append(msg.message_id)
    try:
        await update.effective_chat.delete_messages(msg_ids)
    except:
        pass
    sent = await update.message.reply_text(f"🗑️ {amount - 1} mensagens apagadas.")
    import asyncio
    await asyncio.sleep(3)
    await sent.delete()

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        await update.message.reply_text(
            f"🎉 Bem-vindo(a) {member.mention_html()}!\n"
            "Leia as regras e seja bem-vindo(a) ao grupo!"
        )

async def goodbye(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.left_chat_member
    if user:
        await update.message.reply_text(f"👋 {user.full_name} saiu do grupo.")
