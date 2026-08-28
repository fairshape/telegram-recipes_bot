import math

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.bot.keyboards.callback_factory.callback_data import OpenRecipe, PaginationCallback

PAGE_SIZE = 6


def create_recipes_list_kb(
        i18n: dict, 
        recipes: dict, 
        picked_ids: list[str], 
        current_id: int,
        source: str,  # category, search or favorites 
        query: str,  # name of category and etc.
) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for i in range(current_id, min(current_id + PAGE_SIZE, len(picked_ids))):
        recipe_id = picked_ids[i]
        title = recipes.get(str(recipe_id), {}).get("title", "404 Not Found")
        builder.button(text=f"{i + 1}) {title}", callback_data=OpenRecipe(id=str(recipe_id), previos=current_id, source=source, query=query))

    builder.adjust(1)

    total_pages = math.ceil(len(picked_ids) / PAGE_SIZE)
    current_page = current_id // PAGE_SIZE + 1

    nav_row = []
    if current_id > 0:
        nav_row.append(InlineKeyboardButton(
            text=i18n.get("backward"), callback_data=PaginationCallback(
                direction="backward", 
                current_id=current_id - PAGE_SIZE,
                source=source,
                query=query,
            ).pack()
        ))
    nav_row.append(InlineKeyboardButton(text=f"{current_page}/{total_pages}", callback_data="noop"))
    if current_id + PAGE_SIZE < len(picked_ids):
        nav_row.append(InlineKeyboardButton(
            text=i18n.get("forward"), callback_data=PaginationCallback(
                direction="forward", 
                current_id=current_id + PAGE_SIZE, 
                source=source,
                query=query
            ).pack()
        ))

    builder.row(*nav_row)
    builder.row(InlineKeyboardButton(text=i18n.get("back"), callback_data="menu:back"), width=1)

    return builder.as_markup()