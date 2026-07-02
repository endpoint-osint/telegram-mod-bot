import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN não encontrado no arquivo .env")

ADMIN_IDS = []  # Adicione user IDs dos admins aqui
WARN_LIMIT = 3  # Máximo de warns antes de ban
