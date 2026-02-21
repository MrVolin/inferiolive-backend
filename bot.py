import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from dotenv import load_dotenv
from hltv_parser import get_live_matches

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# Хранилище сообщений для редактирования
subscribers = {}  # chat_id: message_id

# Кнопка открытия Mini App
def main_keyboard():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("🌐 Открыть InferioLive", url=os.getenv("WEBAPP_URL")))
    return kb

@dp.message_handler(commands=["start"])
async def start(msg: types.Message):
    await msg.answer(
        "Привет! Это InferioLive.\n/live — список матчей",
        reply_markup=main_keyboard()
    )

@dp.message_handler(commands=["live"])
async def live(msg: types.Message):
    matches = get_live_matches()
    if not matches:
        await msg.answer("Сейчас нет матчей 😴")
        return
    text = "🎮 LIVE матчи:\n\n"
    for i, m in enumerate(matches):
        text += f"{i+1}. {m['teams'][0]} vs {m['teams'][1]} | Maps: {', '.join(m['maps'])} | {m['time']}\n"
    message = await msg.answer(text)
    subscribers[msg.chat.id] = message.message_id

async def update_loop():
    while True:
        for chat_id, message_id in subscribers.items():
            matches = get_live_matches()
            if matches:
                text = "🎮 LIVE матчи:\n\n"
                for i, m in enumerate(matches):
                    text += f"{i+1}. {m['teams'][0]} vs {m['teams'][1]} | Maps: {', '.join(m['maps'])} | {m['time']}\n"
                try:
                    await bot.edit_message_text(text, chat_id=chat_id, message_id=message_id)
                except:
                    pass
        await asyncio.sleep(30)

if name == "__main__":
    loop = asyncio.get_event_loop()
    loop.create_task(update_loop())
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)