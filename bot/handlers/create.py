from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("create"))
async def create_presentation(message: Message):
    await message.answer(
            "Создание презентации\n\n"
                    "Напиши тему своей будущей презентации."
                        )