from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command


router = Router()

@router.message(Command("start"))
async def user_start_bot(message: Message):
    await message.answer("Salom")
