from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message(lambda message: message.text == "Создать презентацию")
async def create_presentation(message: Message):
    await message.answer(
        "Отлично! Скоро здесь появится генератор презентаций.\n\n"
        "Для начала мы попросим тебя указать тему."
    )


@router.message(lambda message: message.text == "Мои проекты")
async def my_projects(message: Message):
    await message.answer(
        "Здесь будут храниться твои презентации."
    )


@router.message(lambda message: message.text == "Шаблоны")
async def templates(message: Message):
    await message.answer(
        "Доступные стили:\n\n"
        "1. Minimal White\n"
        "2. Premium Corporate\n"
        "3. Modern Technology\n"
        "4. Education"
    )


@router.message(lambda message: message.text == "Помощь")
async def help_handler(message: Message):
    await message.answer(
        "SlideMaker AI — помощник для создания презентаций.\n\n"
        "Используй меню, чтобы начать работу."
    )
