
import os

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo
)

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("9172342381:AAEZqC5I5qVHnBqr-8XcBx1EvNQfbFjk1Oo")
WEBAPP_URL = "https://sigmaunited543.github.io/heart-dodge-rpg/"


def menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "❤️ ОТКРЫТЬ HEART DODGE",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ],
        [
            InlineKeyboardButton(
                "📖 Сюжет и правила",
                callback_data="rules"
            )
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❤️ HEART DODGE\n"
        "ECHOES OF THE VOID\n\n"
        "Мир погрузился во тьму.\n"
        "Из таинственной Пустоты появляются "
        "ужасные существа.\n\n"
        "Ты — Элиан, маленькое живое сердце.\n"
        "Твоя задача — исследовать забытые земли, "
        "собирать реликвии и закрыть врата Пустоты.\n\n"
        "⚔️ Сражайся с монстрами.\n"
        "🪙 Собирай шелинги.\n"
        "🛒 Покупай оружие.\n"
        "🧪 Используй лечебные зелья.\n"
        "🗺️ Исследуй четыре локации.\n\n"
        "Готов отправиться в путешествие?",
        reply_markup=menu()
    )


async def handle_rules(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text(
        "📖 HEART DODGE — ПРАВИЛА\n\n"
        "❤️ Здоровье: 100 HP.\n\n"
        "⚔️ Сражения:\n"
        "• Атакуй монстров своим оружием.\n"
        "• Используй зелья для восстановления HP.\n"
        "• Можешь попытаться сбежать.\n\n"
        "🎒 Инвентарь:\n"
        "• Выбирай оружие.\n"
        "• Собирай лечебные предметы.\n"
        "• Храни найденные реликвии.\n\n"
        "🪙 Экономика:\n"
        "• Монстры оставляют шелинги.\n"
        "• Торговцы продают оружие и зелья.\n\n"
        "🗺️ Мир:\n"
        "1. Забытый посёлок.\n"
        "2. Шепчущий лес.\n"
        "3. Крепость Пепла.\n"
        "4. Сердце Пустоты.\n\n"
        "Удачи, Элиан!",
        reply_markup=menu()
    )


def main():
    if not TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN. "
            "Добавь токен в переменные окружения."
        )

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        CallbackQueryHandler(handle_rules, pattern="^rules$")
    )

    print("HEART DODGE RPG запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
