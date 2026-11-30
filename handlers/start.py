from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

start_router = Router()

@start_router.message(CommandStart())
async def cmd_hello_and_start(msg: Message):
    await msg.answer(f'Привет, {msg.from_user.full_name}')