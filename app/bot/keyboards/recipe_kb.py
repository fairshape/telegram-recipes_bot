from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup

from app.bot.keyboards.callback_factory.callback_data import BackCallback, RecipeCookingCallback, OpenRecipe

def create_recipe_kb(favorite_ids: list[str] | None, i18n: dict[str, str], source: str, query: str | None, previos: int, id: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(text=i18n.get("recipe_cooking"), callback_data=RecipeCookingCallback(previos=previos, source=source, query=query, id=id))
    if favorite_ids is None:
        builder.button(text=i18n.get("recipe_add_to_favorite"), callback_data=f"add:{id}")
    elif str(id) in favorite_ids:
        builder.button(text=i18n.get("recipe_remove_from_favorites"), callback_data=f"remove:{id}")
    else:  # id not in favorite_ids
        builder.button(text=i18n.get("recipe_add_to_favorite"), callback_data=f"add:{id}")
    
    builder.button(text=i18n.get("recipe_back"), callback_data=BackCallback(previos=previos, source=source, query=query))

    builder.adjust(2)

    return builder.as_markup()

def create_recipe_back_kb(i18n: dict[str, str], id: str, previos: int, source: str, query: str | None):
    builder = InlineKeyboardBuilder()

    builder.button(text=i18n.get("recipe_back_cooking"), callback_data=OpenRecipe(previos=previos, source=source, query=query, id=id,))

    builder.adjust(1)

    return builder.as_markup()