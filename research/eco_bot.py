import logging
from aiogram import Bot, Dispatcher, executor, types
from dotenv import load_dotenv
import os


load_dotenv()
Telegram_API = os.getenv('telegram_token')
# print(Telegram_API)
# print("hiiii")
#configure logging
logging.basicConfig(level=logging.INFO)

#initialize bot and dispatcher
bot = Bot(token=Telegram_API)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start', 'help'])
async def command_start_handler(message: types.Message):

    ''' this handler will  recieve message with /start or /help command'''


    await message.reply("Hi! I am EcoBot 🤖. I am here to help you to be more eco-friendly.")



if __name__=="__main__":
    executor.start_polling(dp, skip_updates=True)