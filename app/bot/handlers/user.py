import logging
from contextlib import suppress

from aiogram import Bot, Router, F
from aiogram.enums import BotCommandScopeType
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import KICKED, ChatMemberUpdatedFilter, Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import BotCommandScopeChat, ChatMemberUpdated, Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from app.bot.enums.roles import UserRole
from app.bot.keyboards.menu_button import get_main_menu_commands
from app.bot.keyboards.menu_kb import create_menu_kb
from app.bot.keyboards.categories import create_categories_kb
from app.bot.keyboards.recipes_list import create_recipes_list_kb
from app.bot.keyboards.recipe_kb import create_recipe_kb, create_recipe_back_kb
from app.bot.keyboards.callback_factory.callback_data import CategoryCallback, PaginationCallback, OpenRecipe, RecipeCookingCallback, BackCallback
from app.bot.states.states import LangSG
from app.infrastructure.database.db import (
    add_user,
    change_user_alive_status,
    get_user,
    get_user_lang,
    get_favourite_recipes,
    add_favourite_recipe,
    remove_favourite_recipe
)
from app.services.services import search_by_title, format_recipe_card, format_recipe_steps
from psycopg.connection_async import AsyncConnection

logger = logging.getLogger(__name__)

# Инициализируем роутер уровня модуля
user_router = Router()


# Этот хэндлер срабатывает на команду /start
@user_router.message(CommandStart())
async def process_start_command(
    message: Message, 
    conn: AsyncConnection, 
    bot: Bot, 
    i18n: dict[str, str], 
    state: FSMContext, 
    admin_ids: list[int],
    translations: dict
):
    user_row = await get_user(conn, user_id=message.from_user.id)
    if user_row is None:
        if message.from_user.id in admin_ids:
            user_role = UserRole.ADMIN
        else:
            user_role = UserRole.USER

        await add_user(
            conn,
            user_id=message.from_user.id,
            username=message.from_user.username,
            language=message.from_user.language_code,
            role=user_role
        )
    else:
        user_role = UserRole(user_row[4])
        await change_user_alive_status(
            conn, 
            is_alive=True, 
            user_id=message.from_user.id, 
        )

    if await state.get_state() == LangSG.lang:
        data = await state.get_data()
        with suppress(TelegramBadRequest):
            msg_id = data.get("lang_settings_msg_id")
            if msg_id:
                await bot.edit_message_reply_markup(chat_id=message.from_user.id, message_id=msg_id)
        user_lang = await get_user_lang(conn, user_id=message.from_user.id)
        i18n = translations.get(user_lang)

    if await state.get_state() == LangSG.search:
        await state.set_state(None)
    
    await bot.set_my_commands(
        commands=get_main_menu_commands(i18n=i18n, role=user_role),
        scope=BotCommandScopeChat(
            type=BotCommandScopeType.CHAT,
            chat_id=message.from_user.id
        )
    )

    await message.answer(text=i18n.get("/start"))
    await state.clear()


@user_router.message(StateFilter(LangSG.search), F.text)
async def proccess_search_message(
    message: Message,
    state: FSMContext,
    i18n: dict[str, str],
    recipes: dict,
):
    query = message.text
    picked_ids = search_by_title(recipes=recipes, query=query)

    if not picked_ids:
        await message.answer(i18n.get("search_results_empty").format(query=query))
        return

    text_template = i18n.get("search_results_title")
    await message.answer(
        text=text_template.format(query=query, count=len(picked_ids)),
        reply_markup=create_recipes_list_kb(
            i18n=i18n,
            recipes=recipes,
            picked_ids=picked_ids,
            current_id=0,
            source="search",
            query=query,
        )
    )
    await state.set_state(None)


@user_router.message(StateFilter(LangSG.search))
async def proccess_wrong_format_search_message(message: Message, i18n: dict[str, str]):
    await message.answer(i18n.get("search_wrong_format"))


# Этот хэндлер срабатывает на команду /help
@user_router.message(Command(commands="help"))
async def process_help_command(message: Message, i18n: dict[str, str]):
    await message.answer(text=i18n.get("/help"))


# Этот хэндлер будет срабатывать на блокировку бота пользователем
@user_router.my_chat_member(ChatMemberUpdatedFilter(member_status_changed=KICKED))
async def process_user_blocked_bot(event: ChatMemberUpdated, conn: AsyncConnection):
    logger.info("User %d has blocked the bot", event.from_user.id)
    await change_user_alive_status(conn, user_id=event.from_user.id, is_alive=False)


# Этот хэндлер будет отвечать на команду /menu
@user_router.message(Command(commands="menu"))
async def proccess_menu_command(message: Message, i18n: dict[str, str]):
    await message.answer(
        text=i18n.get("menu"),
        reply_markup=create_menu_kb(i18n)
    )


# Этот хэндлер обрабатывает кнопку назад
@user_router.callback_query(F.data == "menu:back")
async def proccess_back_to_menu_callback(callback: CallbackQuery, i18n: dict):
    await callback.message.edit_text(
        text=i18n.get("menu"),
        reply_markup=create_menu_kb(i18n)
    )
    await callback.answer()


# Этот хэндлер обрабатывает кнопку Каталог
@user_router.callback_query(F.data == "menu_catalog")
async def proccess_menu_catalog_callback(callback: CallbackQuery, i18n: dict, categories: dict):
    await callback.message.edit_text(
        text=i18n.get("catalog"),
        reply_markup=create_categories_kb(i18n, categories)
    )
    await callback.answer()


# Этот хэндлер обрабатывает нажатие на кнопку одной из категорий
@user_router.callback_query(CategoryCallback.filter())
async def proccess_press_category_callback(
    callback: CallbackQuery, 
    callback_data: CategoryCallback, 
    i18n: dict[str, str], 
    recipes: dict,
    categories: dict[str, list]
):
    picked_category_name: str = callback_data.name
    
    picked_categories: list = categories.get(picked_category_name, [])

    translated_category = i18n.get(picked_category_name) or picked_category_name

    if not picked_categories:
        text_empty = i18n.get("category_recipes_empty", "В категории {} пока нет рецептов.").format(category=translated_category)
        await callback.message.edit_text(text=text_empty)
        await callback.answer()
        return

    text_template = i18n.get("category_recipes", "Рецепты категории {}:")

    await callback.message.edit_text(
        text=text_template.format(category=translated_category),
        reply_markup=create_recipes_list_kb(
            i18n=i18n,
            recipes=recipes,
            picked_ids=picked_categories,
            current_id=0,
            source="category",
            query=picked_category_name
        )
    )
    await callback.answer()

@user_router.callback_query(F.data == "noop")
async def proccess_ignore_noop_callback(callback: CallbackQuery):
    await callback.answer()

@user_router.callback_query(PaginationCallback.filter(F.direction == "backward"))
async def proccess_backward_callback(
    callback: CallbackQuery, 
    callback_data: PaginationCallback,
    conn: AsyncConnection,
    i18n: dict[str, str],
    recipes: dict,
    categories: dict[str, list],
):
    current_id = callback_data.current_id
    source = callback_data.source

    if source == "category":
        picked_ids = categories.get(callback_data.query, [])
    elif source == "favorites":
        int_favorite_ids = await get_favourite_recipes(conn, user_id=callback.from_user.id)
        picked_ids = [str(fid) for fid in int_favorite_ids] if int_favorite_ids else []
    elif source == "search":
        picked_ids = search_by_title(recipes, callback_data.query)

    if not picked_ids:
        await callback.message.edit_text(text=i18n.get("recipes_empty"))
        await callback.answer()
        return

    kb = create_recipes_list_kb(
        i18n=i18n,
        recipes=recipes,
        picked_ids=picked_ids,
        current_id=current_id,
        source=source,
        query=callback_data.query,
    )
    try:
        await callback.message.edit_reply_markup(reply_markup=kb)
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e):
            raise
    await callback.answer()

@user_router.callback_query(PaginationCallback.filter(F.direction == "forward"))
async def proccess_forward_callback(
    callback: CallbackQuery, 
    callback_data: PaginationCallback,
    conn: AsyncConnection,
    i18n: dict[str, str],
    recipes: dict,
    categories: dict[str, list],
):
    current_id = callback_data.current_id
    source = callback_data.source
    
    if source == "category":
        picked_ids = categories.get(callback_data.query, [])
    elif source == "favorites":
        int_favorite_ids = await get_favourite_recipes(conn, user_id=callback.from_user.id)
        picked_ids = [str(fid) for fid in int_favorite_ids] if int_favorite_ids else []
    elif source == "search":
        picked_ids = search_by_title(recipes, callback_data.query)
    
    if not picked_ids:
        await callback.message.edit_text(text=i18n.get("recipes_empty"))
        await callback.answer()
        return
    
    kb = create_recipes_list_kb(
        i18n=i18n,
        recipes=recipes,
        picked_ids=picked_ids,
        current_id=current_id,
        source=source,
        query=callback_data.query,
    )
    try:
        await callback.message.edit_reply_markup(reply_markup=kb)
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e):
            raise
    await callback.answer()

@user_router.callback_query(F.data == "menu_favorites")
async def proccess_menu_favorites_callback(
    callback: CallbackQuery,
    conn: AsyncConnection,
    i18n: dict[str, str],
    recipes: dict,
):
    picked_ids = await get_favourite_recipes(conn, user_id=callback.from_user.id)

    if picked_ids == None:
        await callback.message.edit_text(text=i18n.get("favorites_empty"))
        await callback.answer()
        return

    await callback.message.edit_text(
        text=i18n.get("favorites_title"),
        reply_markup=create_recipes_list_kb(
            i18n=i18n,
            recipes=recipes,
            picked_ids=picked_ids,
            current_id=0,
            source="favorites",
            query=None,
        )
    )
    await callback.answer()


@user_router.callback_query(F.data == "menu_search")
async def proccess_menu_search_callback(
    callback: CallbackQuery,
    state: FSMContext,
    i18n: dict[str, str],
):
    await state.set_state(LangSG.search)
    await callback.message.edit_text(text=i18n.get("search_prompt"))
    await callback.answer()


@user_router.callback_query(OpenRecipe.filter())
async def proccess_open_recipe_callback(
    callback: CallbackQuery,
    callback_data: OpenRecipe,
    conn: AsyncConnection,
    i18n: dict[str, str],
    recipes: dict,
):
    id = callback_data.id
    recipe_dict = recipes.get(id)

    int_favorite_ids = await get_favourite_recipes(conn, user_id=callback.from_user.id)
    favorite_ids = [str(fid) for fid in int_favorite_ids] if int_favorite_ids else []

    await callback.message.delete()
    await callback.message.answer_photo(
        photo=recipe_dict.get("image"),
        caption=format_recipe_card(recipe=recipe_dict, i18n=i18n),
        reply_markup=create_recipe_kb(
            favorite_ids=favorite_ids,
            i18n=i18n,
            source=callback_data.source,
            query=callback_data.query,
            previos=callback_data.previos,
            id=callback_data.id,
        )
    )


@user_router.callback_query(RecipeCookingCallback.filter())
async def proccess_open_steps_recipe_callback(callback: CallbackQuery, callback_data: RecipeCookingCallback, i18n: dict[str, str], recipes: dict):
    recipe_dict = recipes.get(callback_data.id)

    await callback.message.delete()
    await callback.message.answer(
        text=format_recipe_steps(recipe_dict, i18n),
        reply_markup=create_recipe_back_kb(
            i18n,
            id=callback_data.id,
            previos=callback_data.previos,
            source=callback_data.source,
            query=callback_data.query,
        )
    )
    await callback.answer()


@user_router.callback_query(F.data.startswith("add:"))
async def proccess_recipe_add_to_favorites_callback(callback: CallbackQuery, conn: AsyncConnection, i18n: dict[str, str]):
    recipe_id=int(callback.data.split(":")[1])
    await add_favourite_recipe(
        conn, 
        user_id=callback.from_user.id,
        recipe_id=recipe_id,
    )
    await callback.answer(text=i18n.get("recipe_added_to_favorites"), show_alert=True)


@user_router.callback_query(F.data.startswith("remove:"))
async def proccess_recipe_remove_from_favorites_callback(callback: CallbackQuery, conn: AsyncConnection, i18n: dict[str, str]):
    recipe_id=int(callback.data.split(":")[1])
    await remove_favourite_recipe(
        conn, 
        user_id=callback.from_user.id,
        recipe_id=recipe_id,
    )
    await callback.answer(text=i18n.get("recipe_removed_from_favorites"), show_alert=True)


@user_router.callback_query(BackCallback.filter())
async def proccess_back_from_recipe_callback(
    callback: CallbackQuery,
    callback_data: BackCallback,
    conn: AsyncConnection,
    i18n: dict[str, str],
    recipes: dict,
    categories: dict,
):
    current_id = callback_data.previos
    source = callback_data.source
        
    if source == "category":
        picked_ids = categories.get(callback_data.query, [])
        text=i18n.get("category_recipes").format(category=callback_data.query)
    elif source == "favorites":
        int_favorite_ids = await get_favourite_recipes(conn, user_id=callback.from_user.id)
        picked_ids = [str(fid) for fid in int_favorite_ids] if int_favorite_ids else []
        text=i18n.get("favorites_title")
    elif source == "search":
        picked_ids = search_by_title(recipes, callback_data.query)
        text=i18n.get("search_results_title").format(query=callback_data.query, count=len(picked_ids))

    if not picked_ids:
        await callback.message.delete()
        await callback.message.answer(text=i18n.get("recipes_empty"))
        await callback.answer()
        return

    await callback.message.delete()
    await callback.message.answer(
        text=text,
        reply_markup=create_recipes_list_kb(
            i18n=i18n,
            recipes=recipes,
            picked_ids=picked_ids,
            current_id=current_id,
            source=callback_data.source,
            query=callback_data.query,
        )
    )
    await callback.answer()

    
