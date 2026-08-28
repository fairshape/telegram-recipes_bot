from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from app.bot.keyboards.callback_factory.callback_data import CategoryCallback

def create_categories_kb(lexicon: dict[str, str], categories: dict) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for key in categories.keys():
        builder.button(
            text=lexicon.get(key, key),
            callback_data=CategoryCallback(name=key).pack(),
        )

    builder.adjust(2)  # категории — по 2 кнопки в ряд

    builder.row(
        InlineKeyboardButton(
            text=lexicon.get("back", "⬅️ Назад"),
            callback_data="menu:back",  # или свой callback для "назад"
        ),
        width=1,
    )

    return builder.as_markup()
