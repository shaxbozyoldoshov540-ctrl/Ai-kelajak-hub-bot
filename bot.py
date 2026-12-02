"""
AI KELAJAK HUB - Telegram bot MVP
Python 3.10+
Install: pip install -r requirements.txt
Run:     python bot.py

Create a bot with Telegram's official BotFather and place the token in .env.
Do not share your token or commit .env to source control.
"""
import os
import logging
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from telegram import (
    Update, ReplyKeyboardMarkup, KeyboardButton,
    ReplyKeyboardRemove
)
from telegram.ext import (
    Application, CommandHandler, MessageHandler, ContextTypes, filters
)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "").strip()
BUSINESS_NAME = os.getenv("BUSINESS_NAME", "AI KELAJAK HUB")
CONTACT_USERNAME = os.getenv("CONTACT_USERNAME", "").strip().lstrip("@")

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

MENU = ReplyKeyboardMarkup(
    [
        [KeyboardButton("🤖 AI xizmatlari"), KeyboardButton("💼 Tariflar")],
        [KeyboardButton("📝 Buyurtma qoldirish"), KeyboardButton("ℹ️ Biz haqimizda")],
        [KeyboardButton("👨‍💻 Operator bilan bog‘lanish")]
    ],
    resize_keyboard=True
)

SERVICES = (
    "🤖 *AI KELAJAK HUB xizmatlari*\\n\\n"
    "1. AI Telegram yordamchi – mijoz savollariga javob va buyurtma qabul qilish.\\n"
    "2. Biznes avtomatlashtirish – takroriy ishlarni soddalashtirish.\\n"
    "3. AI hujjat – hujjatlardan ma’lumot ajratish va hisobot loyihalari.\\n"
    "4. AI ta’lim – test, o‘quv materiali va konsultatsiya vositalari.\\n\\n"
    "Xizmatlar mijoz ehtiyojiga qarab alohida sozlanadi."
)

PRICES = (
    "💼 *Dastlabki tariflar*\\n\\n"
    "START – 1 500 000 so‘mdan\\n"
    "Oddiy Telegram bot.\\n\\n"
    "BUSINESS – 3 000 000 so‘mdan\\n"
    "AI yordamchi va buyurtma oqimi.\\n\\n"
    "PRO – 5 000 000 so‘mdan\\n"
    "Maxsus avtomatlashtirish.\\n\\n"
    "Texnik xizmat – 300 000 so‘m/oydan.\\n\\n"
    "Yakuniy narx vazifa va integratsiyalarga qarab kelishiladi."
)

ABOUT = (
    "🌱 *AI KELAJAK HUB*\\n\\n"
    "Payariq tumanidan boshlanadigan AI va IT xizmatlari loyihasi. "
    "Maqsadimiz – mahalliy tadbirkorlar va tashkilotlarning kundalik "
    "muammolarini raqamli yechimlar bilan yengillashtirish.\\n\\n"
    "Hudud: Payariq tumani, Samarqand viloyati.\\n"
    "Botning ushbu versiyasi MVP/demo hisoblanadi."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info("start user_id=%s", user.id if user else "unknown")
    await update.message.reply_text(
        f"Assalomu alaykum! 👋\\n"
        f"*{BUSINESS_NAME}* botiga xush kelibsiz.\\n\\n"
        "AI va IT xizmatlarimiz bilan tanishing yoki buyurtma qoldiring.",
        reply_markup=MENU,
        parse_mode="Markdown"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Menyudan xizmatni tanlang. Buyurtma uchun “📝 Buyurtma qoldirish” tugmasini bosing."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    text = update.message.text.strip()

    if text == "🤖 AI xizmatlari":
        await update.message.reply_text(SERVICES, parse_mode="Markdown", reply_markup=MENU)
    elif text == "💼 Tariflar":
        await update.message.reply_text(PRICES, parse_mode="Markdown", reply_markup=MENU)
    elif text == "ℹ️ Biz haqimizda":
        await update.message.reply_text(ABOUT, parse_mode="Markdown", reply_markup=MENU)
    elif text == "📝 Buyurtma qoldirish":
        context.user_data["awaiting_order"] = True
        await update.message.reply_text(
            "Buyurtma matnida faqat kerakli ishni yozing: biznes turi, qanday muammo va qanday natija kerak.\\n\\n"
            "Telefon, parol, karta raqami yoki boshqa maxfiy ma’lumotlarni yubormang.",
            reply_markup=ReplyKeyboardRemove()
        )
    elif text == "👨‍💻 Operator bilan bog‘lanish":
        if CONTACT_USERNAME:
            await update.message.reply_text(f"Operator: @{CONTACT_USERNAME}", reply_markup=MENU)
        else:
            await update.message.reply_text(
                "Operator bilan bog‘lanish uchun bot egasi bilan aloqa ma’lumotini sozlang.",
                reply_markup=MENU
            )
    elif context.user_data.get("awaiting_order"):
        context.user_data["awaiting_order"] = False
        user = update.effective_user
        user_label = f"@{user.username}" if user and user.username else f"Telegram ID: {user.id}"
        order_text = (
            "📥 Yangi murojaat\\n"
            f"Vaqt: {datetime.now(timezone.utc).isoformat()}\\n"
            f"Foydalanuvchi: {user_label}\\n"
            f"Matn: {text[:2500]}"
        )
        if ADMIN_CHAT_ID:
            try:
                await context.bot.send_message(chat_id=int(ADMIN_CHAT_ID), text=order_text)
            except Exception:
                logger.exception("Admin notification failed")
        await update.message.reply_text(
            "Rahmat! Murojaatingiz qabul qilindi. Operator imkon qadar tez bog‘lanadi.\\n"
            "Eslatma: bu demo versiyada javob berish muddati kafolatlanmaydi.",
            reply_markup=MENU
        )
    else:
        await update.message.reply_text(
            "Xabaringizni oldim. Men hozircha menyudagi xizmatlar va buyurtmalar bo‘yicha yordam bera olaman.",
            reply_markup=MENU
        )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.exception("Unhandled bot error", exc_info=context.error)

def main():
    if not BOT_TOKEN:
        raise SystemExit(
            "BOT_TOKEN topilmadi. .env.example faylidan .env yarating va BotFather tokenini kiriting."
        )
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_error_handler(error_handler)
    logger.info("%s bot started", BUSINESS_NAME)
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
