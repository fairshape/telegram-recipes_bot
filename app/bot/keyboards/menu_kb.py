from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

def create_menu_kb(lexicon: dict) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(text=lexicon.get("menu_catalog"), callback_data="menu_catalog")
    builder.button(text=lexicon.get("menu_favorites"), callback_data="menu_favorites")
    builder.button(text=lexicon.get("menu_search"), callback_data="menu_search")

    builder.adjust(1)

    return builder.as_markup()