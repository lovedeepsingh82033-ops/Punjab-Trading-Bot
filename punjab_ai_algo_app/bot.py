"""PUNJAB AI ALGO Telegram companion — educational demo only."""
import logging
import os
from datetime import datetime
from zoneinfo import ZoneInfo

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
log = logging.getLogger("punjab-ai-algo")

DASHBOARD_URL = "https://punjab-ai-algo.streamlit.app/"
DISCLAIMER = (
    "Educational research / paper-demo only. No live prices, "
    "financial advice, UP/DOWN trade calls, broker connection, or order execution."
)

MENU_TEXT = (
    "⚡ PUNJAB AI ALGO\n"
    "━━━━━━━━━━━━━━━━━━\n"
    "ਤੁਹਾਡਾ AI Learning & Demo Control Panel\n\n"
    "ਹੇਠਾਂ ਦਿੱਤੇ ਮੀਨੂ ਵਿੱਚੋਂ ਕੋਈ ਭਾਗ ਚੁਣੋ।"
)


def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(
            "🌐 Open Demo Dashboard",
            web_app=WebAppInfo(url=DASHBOARD_URL),
        )],
        [
            InlineKeyboardButton("📚 AI Learning", callback_data="learn"),
            InlineKeyboardButton("📊 Demo Research", callback_data="research"),
        ],
        [
            InlineKeyboardButton("🌍 Markets Guide", callback_data="markets"),
            InlineKeyboardButton("🗂️ Research Journal", callback_data="journal"),
        ],
        [
            InlineKeyboardButton("🕒 Jordan Time", callback_data="time"),
            InlineKeyboardButton("🛡️ System Status", callback_data="status"),
        ],
        [
            InlineKeyboardButton("⚙️ Help & Commands", callback_data="help"),
            InlineKeyboardButton("🏠 Main Menu", callback_data="menu"),
        ],
    ])


def back_keyboard():
    return InlineKeyboardMarkup([[
        InlineKeyboardButton("🏠 Main Menu", callback_data="menu"),
        InlineKeyboardButton("🌐 Dashboard", web_app=WebAppInfo(url=DASHBOARD_URL)),
    ]])


def jordan_clock():
    return datetime.now(ZoneInfo("Asia/Amman")).strftime("%A, %d %B %Y · %I:%M:%S %p")


def status_text():
    return (
        "🛡️ SYSTEM STATUS\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "🟢 Telegram bot process: running\n"
        "📊 Data mode: educational demo only\n"
        "🕒 Jordan timezone: enabled\n"
        "📡 Live market feed: not connected\n"
        "🗂️ Cloud database: not configured\n"
        "🤖 External AI provider: not connected\n"
        "🔒 Broker / order execution: disabled\n\n"
        "Note: this screen reports configured capabilities, not external uptime."
    )


def section_text(section):
    pages = {
        "learn": (
            "📚 AI LEARNING ASSISTANT\n━━━━━━━━━━━━━━━━━━\n"
            "ਇੱਥੇ ਤੁਸੀਂ ਇਹ ਸਿੱਖ ਸਕਦੇ ਹੋ:\n"
            "• Candlestick ਦੇ ਮੁੱਢਲੇ ਅਰਥ\n"
            "• Support ਅਤੇ Resistance ਕੀ ਹਨ\n"
            "• Trend ਅਤੇ sideways market ਦੀ ਪਛਾਣ\n"
            "• Risk management ਅਤੇ demo journaling\n\n"
            "ਇਹ ਸਿੱਖਿਆ ਲਈ ਹੈ; ਕਿਸੇ ਅਸਲੀ ਟ੍ਰੇਡ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ।"
        ),
        "research": (
            "📊 DEMO MARKET RESEARCH\n━━━━━━━━━━━━━━━━━━\n"
            "Dashboard ਵਿੱਚ FX, Crypto ਅਤੇ Commodities ਦੇ ਨਾਂਵਾਂ ਨਾਲ "
            "ਸਿਮੂਲੇਟ ਕੀਤਾ ਚਾਰਟ ਵੇਖ ਸਕਦੇ ਹੋ।\n"
            "Timeframes: M1 · M2 · M3 · M10 · M30 · H1 · H4\n\n"
            "ਚਾਰਟ synthetic ਹੈ—live ਜਾਂ historical market data ਨਹੀਂ। "
            "ਇਸ ਤੋਂ UP/DOWN ਫੈਸਲਾ ਨਹੀਂ ਬਣਾਇਆ ਜਾਂਦਾ।"
        ),
        "markets": (
            "🌍 MARKETS GUIDE\n━━━━━━━━━━━━━━━━━━\n"
            "ਉਦਾਹਰਨਾਂ: EUR/USD, GBP/USD, USD/JPY, BTC/USD, ETH/USD, XAU/USD.\n\n"
            "ਇਹ ਸਿਰਫ਼ ਸਿੱਖਣ ਲਈ instruments ਦੀ ਸੂਚੀ ਹੈ। "
            "ਇਸ ਵੇਲੇ ਕੋਈ live quote feed ਜੁੜੀ ਨਹੀਂ।"
        ),
        "journal": (
            "🗂️ RESEARCH JOURNAL\n━━━━━━━━━━━━━━━━━━\n"
            "Dashboard ਖੋਲ੍ਹ ਕੇ ਆਪਣੀ educational observation ਲਿਖੋ। "
            "Save Research Note ਨਾਲ ਨੋਟ ਸੇਵ ਕਰੋ ਅਤੇ Research History ਤੋਂ "
            "CSV export ਕਰੋ।\n\n"
            "Hosting ਉੱਤੇ local storage reset ਹੋ ਸਕਦੀ ਹੈ; reliable cloud "
            "persistence ਲਈ managed database ਹਾਲੇ configure ਨਹੀਂ।"
        ),
        "time": (
            "🕒 JORDAN LIVE TIME\n━━━━━━━━━━━━━━━━━━\n"
            f"{jordan_clock()}\n\n"
            "Timezone: Asia/Amman"
        ),
        "status": status_text(),
        "help": (
            "⚙️ BOT COMMANDS\n━━━━━━━━━━━━━━━━━━\n"
            "/start — Main menu\n"
            "/app — Open dashboard\n"
            "/status — System status\n"
            "/time — Jordan time\n"
            "/learn — Learning topics\n"
            "/research — Demo research info\n"
            "/markets — Markets guide\n"
            "/journal — Research journal info\n"
            "/help — Commands\n\n"
            "ਸਾਰੇ modules educational demo ਲਈ ਹਨ।"
        ),
    }
    return pages.get(section, MENU_TEXT)


async def show_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        MENU_TEXT + "\n\n" + DISCLAIMER,
        reply_markup=main_keyboard(),
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await show_menu(update, context)


async def app_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "🌐 PUNJAB AI ALGO Demo Dashboard",
        reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton(
                "Open Dashboard",
                web_app=WebAppInfo(url=DASHBOARD_URL),
            )
        ], [
            InlineKeyboardButton("🏠 Main Menu", callback_data="menu")
        ]]),
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(status_text(), reply_markup=back_keyboard())


async def time_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "🕒 Jordan Time\n" + jordan_clock(),
        reply_markup=back_keyboard(),
    )


async def section_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    section = update.effective_message.text.split()[0].lstrip("/").lower()
    await update.effective_message.reply_text(
        section_text(section), reply_markup=back_keyboard()
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        section_text("help"), reply_markup=back_keyboard()
    )


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    section = query.data
    if section == "menu":
        await query.edit_message_text(
            MENU_TEXT + "\n\n" + DISCLAIMER,
            reply_markup=main_keyboard(),
        )
        return
    await query.edit_message_text(
        section_text(section),
        reply_markup=back_keyboard(),
    )


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "Set TELEGRAM_BOT_TOKEN in hosting secrets. Never commit or share it."
        )

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("app", app_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("time", time_command))
    app.add_handler(CommandHandler("learn", section_command))
    app.add_handler(CommandHandler("research", section_command))
    app.add_handler(CommandHandler("markets", section_command))
    app.add_handler(CommandHandler("journal", section_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(menu_callback))

    log.info("Starting PUNJAB AI ALGO educational demo bot")
    app.run_polling()


if __name__ == "__main__":
    main()
