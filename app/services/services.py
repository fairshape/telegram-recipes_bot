from collections import defaultdict
 
 
def group_ids_by_category(recipes: dict) -> dict[str, list[str]]:
    """
    Группирует id рецептов по категориям.
 
    :param recipes: {id: {..., "category": ...}, ...}
    :return: {category: [id, id, ...], ...}
    """
    by_category: dict[str, list[str]] = defaultdict(list)
 
    for recipe_id, recipe in recipes.items():
        category = recipe.get("category", "Без категории")
        by_category[category].append(recipe_id)
 
    return dict(by_category)

def search_by_title(recipes: dict[str, dict], query: str) -> list[dict]:
    """
    Ищет рецепты, где query встречается в названии (без учёта регистра).

    :param recipes: словарь одного языка, например recipes["ru"] — {recipe_id: {...}}
    :param query: то, что ввёл юзер, например "удон" или "Udon"
    :return: список рецептов (полных словарей), где title содержит query
    """
    query_normalized = query.strip().lower()

    if not query_normalized:
        return []

    matches = []

    for recipe_id, recipe in recipes.items():
        title_normalized = recipe["title"].lower()
        if query_normalized in title_normalized:
            matches.append(recipe_id)

    return matches

def format_recipe_card(recipe: dict, i18n: dict[str, str]) -> str:
    """
    Экран 1: название + категория/кухня + ингредиенты.
    Отправляется как caption к фото. Кнопка "Приготовление" ведёт на format_recipe_steps.
    """
    ingredients_text = "\n".join(f"• {i}" for i in recipe["ingredients"])
    return (
        f"<b>{recipe['title']}</b>\n"
        f"<i>{recipe['category']} · {recipe['area']}</i>\n\n"
        f"🛒 <b>{i18n.get('ingredients')}:</b>\n{ingredients_text}"
    )


def format_recipe_steps(recipe: dict, i18n: dict[str, str]) -> str:
    """
    Экран 2: только шаги приготовления.
    Открывается отдельным сообщением/редактированием по кнопке "Приготовление".
    """
    steps = recipe["steps"].replace("\r\n", "\n")
    return f"<b>{recipe['title']}</b>\n\n👨‍🍳 <b>{i18n.get('steps')}:</b>\n{steps}"