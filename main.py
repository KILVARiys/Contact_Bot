import asyncio
import logging

from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command, CommandStart

TOKEN = 'YOUR_TOKEN'

dp = Dispatcher()

@dp.message(CommandStart())
async def handler_start(message: types.Message):
    await message.answer(
        text=f'''
Здравствуйте, {message.from_user.first_name}
Выберите интересующий вас вариант внизу
''',
        reply_markup=main_kb()
    )

def main_kb():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Обо мне', callback_data='about')],
            [InlineKeyboardButton(text='Портфолио', callback_data='portfolio')],
            [InlineKeyboardButton(text='Контакты', callback_data='contacts')]
        ]
    )
    return keyboard

@dp.callback_query(F.data == 'about')
async def about_me(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='''
YOUR_TEXT
''')

@dp.callback_query(F.data == 'portfolio')
async def my_portfolio(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='''
YOUR_TEXT
''')

@dp.callback_query(F.data == 'contacts')
async def my_contacts(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='''
YOUR_TEXT
''')

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=TOKEN)

    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
