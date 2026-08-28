import json

def get_recipes() -> dict:
    with open("locales/en/recipes_en.json", encoding="utf-8") as f:
        recipes_en = json.load(f)

    with open("locales/ru/recipes_ru.json", encoding="utf-8") as f:
        recipes_ru = json.load(f)

    return {
        "default": "ru",
        "ru": recipes_ru,
        "en": recipes_en,
    }