import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command,CommandStart
from aiogram.types import FSInputFile
from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

sa=ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ism_familiya"),KeyboardButton(text="Rasm")],
        [KeyboardButton(text="Contact",request_contact=True),KeyboardButton(text="Location",request_location=True)],
    ],
    resize_keyboard=True
)

TOKEN="8025426336:AAHcwJ_QG9WphOYfK2a4Yun4dZ9q4N_1OE0"
bot=Bot(token=TOKEN)
dp=Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer("salom", reply_markup=sa)

@dp.message(F.text=="Ism_familiya")
async def answer(msg:Message):
    await msg.answer("Afzalxonov Saidansaf")

@dp.message(F.text.lower()=="rasm")
async def photo_sender(msg:Message):

    photo = FSInputFile("media/rasm/download.jpg")
    await msg.answer_photo(
        photo,
        caption="bu sizning rasmingiz"
    )

async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())
