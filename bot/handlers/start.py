from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.keyboards.main_menu import get_main_menu

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Привет! Я SlideMaker AI.\n\n"
        "Я помогу создавать презентации "
        "с помощью искусственного интеллекта.\n\n"
        "Выбери действие в меню ниже.",
        reply_markup=get_main_menu(),
    )
