import asyncio
import logging

from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command, CommandStart

TOKEN = '8651143099:AAGTQG9TU8p8QGYX6XipSwWUZBVmg7R4_Dk'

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
Меня зовут Сергей, я опытный программист Python с более чем двумя годами практического опыта.
Мои навыки включают глубокое понимание языка Python, умение разрабатывать эффективный и масштабируемый код, опыт работы с базами данных, также использование различных фреймворков и библиотек. Готов внести свой вклад в проекты, где требуется эксперт в Python для достижения совместных целей и успеха команды. Работал с Django, Flask, FastAPI, создавая как веб-приложения, так и API. У меня есть опыт в автоматизации процессов с использованием Selenium и написании скриптов для обработки данных с NumPy.
Также я знаком с базами данных (PostgreSQL, MySQL).
Еще работаю с такими языками как: css, html и js.

Если я подхожу для вашего проекта то нажмите на "Контакты" и свяжитесь со мной для обсуждения деталей сотрудничества.
''')

@dp.callback_query(F.data == 'portfolio')
async def my_portfolio(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='''
Мой github - https://github.com/KILVARiys
''')

@dp.callback_query(F.data == 'contacts')
async def my_contacts(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer(text='''
Telegram - @killouha
Номер телефона - +79965344133
''')

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=TOKEN)

    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())