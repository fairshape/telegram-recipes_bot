EN: dict[str, str] = {
    "/start": "👋 Hi! I'll help you find a recipe for any taste.\n\n"
              "What I can do:\n"
              "🍽 /menu — show the list of recipes\n"
              "⭐ Add dishes to favorites\n"
              "🌍 Work in Russian and English\n\n"
              "Type /menu to get started, or /help if you need a hint.",
    "/help": "📖 How to use the bot:\n\n"
             "/start - restart the bot\n"
             "/menu - view the menu\n"
             "/lang - set interface language\n"
             "/help - view this help",
    "/help_admin": "📖 How to use the bot:\n\n"
                   "/start - restart the bot\n"
                   "/menu - view the menu\n"
                   "/lang - set interface language\n"
                   "/help - view this help\n"
                   "/ban - ban a user\n"
                   "/unban - unban a user\n"
                   "/statistics - view user activity statistics",
    "/lang": "Choose a language",
    "ru": "🇷🇺 Russian",
    "en": "🇬🇧 English",
    "save_lang_button_text": "✅ Save",
    "cancel_lang_button_text": "Cancel",
    "lang_saved": "The language has been successfully set and will be used for the bot's "
                  "interface from now on!\n\nIf you'd like, you can send me something or "
                  "use the /help command",
    "lang_cancelled": "Okay, your language is still: {}.\n\nIf you'd like, you can send me "
                      "something or use the /help command",
    "/start_description": "Restart the bot",
    "/lang_description": "Set interface language",
    "/help_description": "View bot usage help",
    "/menu_description": "Open the menu",
    "/ban_description": "Ban a user (requires user_id or username)",
    "/unban_description": "Unban a user (requires user_id or username)",
    "/statistics_description": "View user activity statistics",
    "empty_ban_answer": "❗ Please specify a user ID or @username.",
    "incorrect_ban_arg": "⚠️ <b>Invalid format.</b>\n\nUse: /ban <code>ID</code> "
                         "or /ban <code>@username</code>",
    "already_banned": "❗ The user is already banned!",
    "successfully_banned": "⚠️ User successfully banned!",
    "no_user": "❗ No such user in the database!",
    "empty_unban_answer": "❗ Please specify a user ID or @username.",
    "incorrect_unban_arg": "⚠️ <b>Invalid format.</b>\n\nUse: /unban <code>ID</code> "
                           "or /unban <code>@username</code>",
    "not_banned": "❗ The user is not banned!",
    "successfully_unbanned": "⚠️ User successfully unbanned!",
    "statistics": "📊 <b>User activity statistics:</b>\n\n{}",

    "menu": "Menu:",
    "catalog": "📚 Choose a dish category:",

    # --- Category -> Recipe list ---
    "category_recipes": "🍲 Recipes in the «{category}» category:",
    "category_recipes_empty": "There are no recipes in the «{category}» category yet 😔",

    "recipes_empty": "This list is empty",

    # --- Favorites ---
    "favorites_title": "Your favorite recipes:",
    "favorites_empty": "You don't have any favorite recipes yet. Add them from the catalog or search ⭐",

    # --- Search by name ---
    "search_prompt": "🔎 Enter the name of the dish you want to find:",

    # --- Search results ---
    "search_results_title": "Found {count} recipes for the query «{query}»:",
    "search_results_empty": "🤷 Nothing found for the query «{query}». Try a different name.",
    "search_wrong_format": "Invalid format ❌",

    # Back button
    "back": "⬅️ Back",

    # Menu: 3 buttons
    "menu_catalog": "📚 Catalog",
    "menu_favorites": "⭐ Favorites",
    "menu_search": "🔎 Search by name",

    # Buttons for a single dish
    "recipe_cooking": "🍳 Cooking",
    "recipe_back_cooking": "🔙 Back to ingredients",
    "recipe_add_to_favorite": "⭐ Add to favorites",
    "recipe_remove_from_favorites": "❌ Remove from favorites",
    "recipe_back": "🔙 Back",

    # Notifications for favorites actions
    "recipe_added_to_favorites": "Recipe added to favorites ✅",
    "recipe_removed_from_favorites": "Recipe removed from favorites 🗑",

    # Category names
    "Beef": "🥩 Beef",
    "Chicken": "🍗 Chicken",
    "Dessert": "🍰 Dessert",
    "Lamb": "🐑 Lamb",
    "Miscellaneous": "🍽️ Miscellaneous",
    "Pasta": "🍝 Pasta",
    "Pork": "🥓 Pork",
    "Seafood": "🦐 Seafood",
    "Side": "🥗 Side",
    "Starter": "🥟 Starter",
    "Vegan": "🌱 Vegan",
    "Vegetarian": "🥦 Vegetarian",
    "Breakfast": "🍳 Breakfast",
    "Goat": "🐐 Goat",

    "backward": "◀️",
    "forward": "▶️",

    "ingredients": "Ingredients",
    "steps": "Steps",
}