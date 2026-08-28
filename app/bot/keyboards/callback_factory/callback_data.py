from aiogram.filters.callback_data import CallbackData

class CategoryCallback(CallbackData, prefix="category"):
    name: str

class PaginationCallback(CallbackData, prefix="pagination"):
    direction: str
    current_id: int
    source: str
    query: str | None

class OpenRecipe(CallbackData, prefix="recipe"):
    id: str 
    previos: int
    source: str
    query: str | None

class BackCallback(CallbackData, prefix="back"):
    previos: int
    source: str
    query: str | None

class RecipeCookingCallback(CallbackData, prefix="cooking"):
    previos: int
    source: str
    query: str | None
    id: str


