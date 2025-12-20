import logging

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.filters.state import State, StatesGroup
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types.reply_keyboard_remove import ReplyKeyboardRemove
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.chat_action import ChatActionSender
import aiohttp
from aiohttp import ClientSession


USERS_TOKEN = {}

router = Router()

class LoginForm(StatesGroup):
    username = State()
    password = State()

@router.message(Command("start"))
async def start(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.button(text="Login", callback_data=f"Login")
    await message.answer("Выполните вход", reply_markup=builder.as_markup())


@router.message(F.text.lower() == "login")
async def login(message: Message, state: FSMContext):
    await message.answer("Writte username: ", reply_markup=ReplyKeyboardRemove())
    await state.set_state(LoginForm.username)


@router.message(F.text, LoginForm.username)
async def cache_username(message: Message, state: FSMContext):
    logging.info(f"Cache username={message.text}")
    await state.update_data(username=message.text)
    await message.answer("Writte password:")
    await state.set_state(LoginForm.password)


async def fetch_token(url: str, data: dict, session: ClientSession) -> str:
    async with session.post(url, json=data) as response:
        return response


@router.message(F.text, LoginForm.password)
async def confirm_login(message: Message, state: FSMContext):
    global USERS_TOKEN
    await state.update_data(password=message.text)

    data = await state.get_data()
    
    async with aiohttp.ClientSession() as session:
        token = await fetch_token("http://localhost:8000/api/users/token", data, session)
    
    if token:
        USERS_TOKEN[message.chat.id] = token
        logging.info(f"Сохранен токен: {token} для пользователя {message.chat.id}")
        await message.answer("Login success.")
    else:
        await message.answer("Login fail. Unable to log in with provided credentials.")
    await state.clear()
    

