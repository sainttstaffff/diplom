import asyncio
from dotenv import load_dotenv
import os
from aiogram import Bot, Dispatcher, types, Router
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command, CommandStart
import smtplib
from email.mime.text import MIMEText

load_dotenv()
TOKEN = os.getenv('TG_BOT_TOKEN')

bot = Bot(token=TOKEN, timeout=60)
dp = Dispatcher()
router = Router()


# --- состояния ---
class OrderForm(StatesGroup):
    address1 = State()
    address2 = State()
    move_size = State()
    date = State()
    name = State()
    email = State()
    phone = State()
    how_find = State()
    utm_source = State()
    utm_medium = State()

# --- старт ---

@router.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await message.answer("Введите адрес ОТКУДА:")
    await state.set_state(OrderForm.address1)

# --- шаги ---

@router.message(OrderForm.address1)
async def step1(message: types.Message, state: FSMContext):
    await state.update_data(Address1=message.text)
    await message.answer("Введите адрес КУДА:")
    await state.set_state(OrderForm.address2)

@router.message(OrderForm.address2)
async def step2(message: types.Message, state: FSMContext):
    await state.update_data(Address2=message.text)
    await message.answer("Что перевозим?")
    await state.set_state(OrderForm.move_size)

@router.message(OrderForm.move_size)
async def step3(message: types.Message, state: FSMContext):
    await state.update_data(MoveSize=message.text)
    await message.answer("Введите дату (YYYY-MM-DD):")
    await state.set_state(OrderForm.date)

@router.message(OrderForm.date)
async def step4(message: types.Message, state: FSMContext):
    await state.update_data(ChooseData=message.text)
    await message.answer("Ваше ФИО:")
    await state.set_state(OrderForm.name)

@router.message(OrderForm.name)
async def step5(message: types.Message, state: FSMContext):
    await state.update_data(YourName=message.text)
    await message.answer("Email:")
    await state.set_state(OrderForm.email)

@router.message(OrderForm.email)
async def step6(message: types.Message, state: FSMContext):
    await state.update_data(YourEmail=message.text)
    await message.answer("Телефон:")
    await state.set_state(OrderForm.phone)

@router.message(OrderForm.phone)
async def step7(message: types.Message, state: FSMContext):
    await state.update_data(PhoneNumber=message.text)
    await message.answer("Как вы нас нашли?")
    await state.set_state(OrderForm.how_find)

@router.message(OrderForm.how_find)
async def step8(message: types.Message, state: FSMContext):
    await state.update_data(HowFindUs=message.text)
    await message.answer("UTM Source:")
    await state.set_state(OrderForm.utm_source)

@router.message(OrderForm.utm_source)
async def step9(message: types.Message, state: FSMContext):
    await state.update_data(UtmSource=message.text)
    await message.answer("UTM Medium:")
    await state.set_state(OrderForm.utm_medium)

# --- финал ---
@router.message(OrderForm.utm_medium)
async def finish(message: types.Message, state: FSMContext):
    await state.update_data(UtmMedium=message.text)
    data = await state.get_data()

    text = "\n".join([f"{k}: {v}" for k, v in data.items()])

    send_email(text)

    await message.answer("✅ Заявка отправлена!")
    await state.clear()


# --- отправка email ---
def send_email(text):
    msg = MIMEText(text)
    msg['Subject'] = 'New order'
    msg['From'] = os.getenv("EMAIL_LOGIN")
    msg['To'] = os.getenv("EMAIL_LOGIN")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(os.getenv("EMAIL_LOGIN"), os.getenv("EMAIL_PASSWORD"))
        server.send_message(msg)


# --- запуск ---
async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())