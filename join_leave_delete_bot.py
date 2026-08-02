"""
Join/Leave Auto-Delete Bot
---------------------------
Is bot ko apne group me admin bana ke add karo (delete messages permission zaroori hai).
Jab bhi koi member join/leave karega, uska service message turant delete ho jayega.

Requirements:
    pip install python-telegram-bot --upgrade

Run:
    python join_leave_delete_bot.py
"""

import os
import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

# ---- CONFIG ----
BOT_TOKEN = os.environ.get("BOT_TOKEN")  # Coolify me env var se set karo

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable set nahi hai!")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def delete_join_leave(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Deletes any message that is a 'user joined' or 'user left' service message."""
    msg = update.message
    if not msg:
        return

    # new_chat_members -> jab koi join kare
    # left_chat_member  -> jab koi leave/kick ho
    if msg.new_chat_members or msg.left_chat_member:
        try:
            await msg.delete()
            logger.info("Deleted a join/leave service message.")
        except Exception as e:
            logger.warning(f"Delete failed (check bot admin rights): {e}")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # filters.StatusUpdate covers new_chat_members / left_chat_member events
    app.add_handler(
        MessageHandler(filters.StatusUpdate.ALL, delete_join_leave)
    )

    logger.info("Bot started... Ctrl+C to stop.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
