from aiogram.fsm.state import State, StatesGroup


class LangSG(StatesGroup):
    lang = State()
    search = State()