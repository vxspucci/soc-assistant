from telegram import Update
from telegram.ext import ContextTypes
from news import get_latest_news
from ai import summarize


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! 👋\n\nЯ SOC Assistant."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Доступные команды:\n"
        "/start — приветствие\n"
        "/help — список команд\n"
        "/brief — последние новости\n"
    )

async def brief(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔄 Собираю последние новости...")

    news = get_latest_news()

    if news is None:
        await update.message.reply_text("❌ Не удалось получить новости.")
        return

    message = "📰 Последние новости:\n\n"

    for article in news:
        text = f"""
        Title: {article['title']}
        Description: {article.get('description', '')}
        """

        summary = summarize(text)

        message += f"📰 {article['title']}\n\n"
        message += f"🧠 {summary}\n\n"
        message += f"🔗 {article['url']}\n\n"

    await update.message.reply_text(message)
