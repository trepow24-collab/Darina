import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

# ========== КОНФИГ ==========
TOKEN = "8797787506:AAHnO7kpQTTHffF41YLks6p3APZQLlLJtP4"
BOT_USERNAME = "Trepowww_bot"

# ========== СОЗДАНИЕ БОТА ==========
bot = Bot(token=TOKEN)
dp = Dispatcher()

# ========== СЧЕТЧИК ==========
counter = 0

# ========== ОБРАБОТЧИКИ ==========
@dp.message(Command("start"))
async def cmd_start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔴 Сказать правду 🔴", callback_data="say_darir")]
    ])
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n"
        f"Я знаю всю правду о Дарире.\n"
        f"Нажми на кнопку или напиши /darir",
        reply_markup=keyboard
    )

@dp.message(Command("darir"))
async def cmd_darir(message: Message):
    global counter
    counter += 1
    await message.answer(f"🔴 ДАРИРА ЛОХ! 🔴\n\n📊 Назван лохом: {counter} раз(а)")

@dp.callback_query(lambda c: c.data == "say_darir")
async def process_callback(callback: types.CallbackQuery):
    global counter
    counter += 1
    await callback.message.answer(f"🔴 ДАРИРА ЛОХ! (уже {counter}-й раз) 🔴")
    await callback.answer()

@dp.message(Command("stats"))
async def cmd_stats(message: Message):
    await message.answer(f"📊 Статистика:\nДарира назван лохом {counter} раз(а)")

@dp.message()
async def catch_all(message: Message):
    if "дарира" in message.text.lower():
        global counter
        counter += 1
        await message.answer(f"🔴 ДАРИРА ЛОХ! 🔴")
    else:
        await message.answer("Напиши /darir чтобы узнать правду")

# ========== ЗАПУСК ==========
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    print("=" * 40)
    print("🤖 БОТ ЗАПУЩЕН")
    print(f"📱 Имя бота: @{BOT_USERNAME}")
    print(f"🔑 Токен: {TOKEN[:20]}...")
    print("💬 Команды: /start, /darir, /stats")
    print("=" * 40)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())