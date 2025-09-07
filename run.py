import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, ChatMemberUpdated
# from aiogram.utils.keyboard import InlineKeyboardBuilder

logging.basicConfig(level=logging.INFO)

bot = Bot(token='8124471187:AAEIsSDJX1hcRXq9V-_vLlT1YbeZOIKte1s')
# @AiogramUchunBot
dp = Dispatcher()


@dp.message(Command('start'))
async def start_handler(message: Message):
    """Start komandasi uchun handler!"""
    await message.answer(
        "Assalomu alaykum hurmatli foydalanuvchi!\n"
        "Men guruhlarga qo'shildi degan xabarni va guruhni tark qildi degan xabarni o'chirib turaman.\n"
        "Meni guruhingizga qo'shing va admin qilib qo'ying! Xabarlarni o'chirishga ruxsat bering!"
    )

@dp.message(Command('help'))
async def help_handler(message: Message):
    """Help komandasi uchun handler!"""
    await message.answer(
        "Bot haqida batafsil ma'lumot\n"
        "Komandalar haqida batafsil ma'lumot\n"
        "Qanday ishlashini yozib chiqasiz\n"
        "Qanday sozlashni yozasiz!\n"
        "Eslatmani yozasiz!"
    )

@dp.message()
async def delete_join_message(message: Message):
    """Oddiy guruhlar uchun qo‘shilish/chiqish xabarlarini o‘chirish"""
    try:
        if message.new_chat_members:
            await message.delete()
            logging.info(f"Guruh {message.chat.id} da qo'shilish xabari o'chirildi!")
        elif message.left_chat_member:
            await message.delete()
            logging.info(f"Guruh {message.chat.id} da chiqib ketish xabari o'chirildi!")
    except Exception as e:
        logging.error(f"Xabarni o'chirishda xatolik yuzaga keldi: {e}")


@dp.chat_member()
async def chat_member_handler(chat_member: ChatMemberUpdated):
    """Superguruhlar uchun qo‘shilish/chiqish xabarlarini o‘chirish"""
    try:
        old_status = chat_member.old_chat_member.status
        new_status = chat_member.new_chat_member.status

        # Yangi a'zo qo‘shilganda
        if old_status in ['left', 'kicked'] and new_status in ['member', 'administrator']:
            msg_id = chat_member.chat.id
            await bot.delete_message(msg_id, chat_member.chat.id)  # superguruh join xabarini o‘chirish

        # A'zo chiqib ketganda
        elif old_status in ['member', 'administrator'] and new_status in ['left', 'kicked']:
            msg_id = chat_member.chat.id
            await bot.delete_message(msg_id, chat_member.chat.id)
    except Exception as e:
        logging.info(f"Chat member handlerda xatolik: {e}")



async def main():
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Botni ishga tushurishda xatolik yuzaga keldi {e}")
    finally:
        await bot.session.close()


if __name__ == '__main__':
    print("Bot ishga tushmoqda...")
    asyncio.run(main())
