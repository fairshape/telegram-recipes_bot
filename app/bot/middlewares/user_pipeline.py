import logging
from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.fsm.context import FSMContext
from aiogram.types import TelegramObject, Update, User
from psycopg import AsyncConnection

from app.infrastructure.database.db import add_user_activity, get_user

# Индексы полей в строке, которую возвращает get_user:
# id, user_id, username, language, role, is_alive, banned, created_at
_LANGUAGE_IDX = 3
_BANNED_IDX = 6

logger = logging.getLogger(__name__)


class UserPipelineMiddleware(BaseMiddleware):
    """
    Объединяет в себе логику четырёх исходных middleware, выполняемую
    для каждого апдейта от известного пользователя, в одном проходе:

      1. ShadowBanMiddleware   — блокировка теневым баном;
      2. LangSettingsMiddleware — обработка смены языка через callback-кнопки;
      3. TranslatorMiddleware   — определение языка и подстановка i18n/recipes;
      4. ActivityCounterMiddleware — запись активности пользователя.

    Порядок эффектов и семантика идентичны исходным middleware:
    сначала проверяется бан, затем (для callback-запросов) обрабатывается
    смена языка, затем подставляются переводы, затем выполняется handler,
    и только ПОСЛЕ успешного выполнения handler'а фиксируется активность
    (как и было: ActivityCounterMiddleware в оригинале оборачивал собой
    LangSettingsMiddleware + TranslatorMiddleware + сам handler).

    Оптимизация относительно оригинала:
      - `state.get_data()` вызывается один раз вместо двух (было отдельно
        в LangSettingsMiddleware и в TranslatorMiddleware);
      - на апдейт создаётся на 3 меньше "оберток" вызова handler().
    """

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: Update,
        data: dict[str, Any],
    ) -> Any:
        user: User | None = data.get("event_from_user")
        if user is None:
            return await handler(event, data)

        conn: AsyncConnection = data.get("conn")
        if conn is None:
            logger.error("Database connection not found in middleware data.")
            raise RuntimeError("Missing database connection in middleware context.")

        # ---- один запрос вместо двух: сразу забираем всю строку пользователя ----
        user_row = await get_user(conn, user_id=user.id)

        if user_row is None:
            # Пользователя ещё нет в таблице users (например, апдейт раньше
            # регистрации через /start) — считаем его не забаненным,
            # язык возьмём позже из user.language_code / state.
            db_lang = None
        else:
            # ---- 1. Shadow-ban ----
            if user_row[_BANNED_IDX]:
                logger.warning("Shadow-banned user tried to interact: %d", user.id)
                if event.callback_query:
                    await event.callback_query.answer()
                return
            db_lang = user_row[_LANGUAGE_IDX]

        # ---- общий доступ к FSM-состоянию (переиспользуется ниже) ----
        state: FSMContext = data.get("state")
        user_context_data: dict = await state.get_data()

        # ---- 2. Обработка смены языка (только для callback-запросов) ----
        if event.callback_query is not None:
            locales: list[str] = data.get("locales")
            cb_data = event.callback_query.data

            if cb_data == "cancel_lang_button_data":
                user_context_data["user_lang"] = None
                await state.set_data(user_context_data)
            elif cb_data in locales and cb_data != user_context_data.get("user_lang"):
                user_context_data["user_lang"] = cb_data
                await state.set_data(user_context_data)

        # ---- 3. Определение языка и подстановка переводов ----
        user_lang = user_context_data.get("user_lang")
        if user_lang is None:
            user_lang = db_lang if db_lang is not None else user.language_code

        translations: dict = data.get("translations")
        translated_recipes: dict = data.get("translated_recipes")

        i18n = translations.get(user_lang)
        recipes = translated_recipes.get(user_lang)

        if i18n is None:
            data["i18n"] = translations[translations["default"]]
            data["recipes"] = translated_recipes[translated_recipes["default"]]
        else:
            data["i18n"] = i18n
            data["recipes"] = recipes

        # ---- выполняем handler ----
        result = await handler(event, data)

        # ---- 4. Запись активности ПОСЛЕ успешного выполнения handler'а ----
        await add_user_activity(conn, user_id=user.id)

        return result
