from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


def get_main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Создать презентацию"),
            ],
            [
                KeyboardButton(text="Мои проекты"),
                KeyboardButton(text="Шаблоны"),
            ],
            [
                KeyboardButton(text="Помощь"),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выбери действие...",
    )
