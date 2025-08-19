import logging
from aiogram import Bot, Dispatcher, executor, types
from dotenv import load_dotenv
import os
import sys
import openai


#load the openai key
load_dotenv()
gemini_api_key=os.getenv('gemini_api_key')
telegram_token = os.getenv('telegram_token')
genai.configure(api_key=gemini_api_key)

class Reference:
    ''' this class will store the previous response from the openai key'''
    def __init__(self) -> None:
        self.response=""

reference = Reference()
model_name = "gemini-2.0-flash"


#initialize bot and dispatcher
bot = Bot(token=telegram_token)
dp = Dispatcher(bot)

def clear_past():
    ''' this function will clear the previous conversation'''
    reference.response=""

@dp.message_handler(commands=['clear'])
async def clear_past_conversation(message: types.Message):
    ''' this handler will clear the previous conversation'''
    clear_past()
    await message.reply("Previous conversation is cleared")

@dp.message_handler(commands=['start', 'help'])
async def command_start_handler(message: types.Message):

    ''' this handler will  recieve message with /start or /help command'''

    helper_command=""" \
    "Hi! I am EcoBot 🤖. I am here to help you to be more eco-friendly. \n" \
    "You can ask me anything about eco-friendly practices and I will try to help you. \n"
     you can do this kind of operations
     /1. /start - to start the bot
      /2. /help - to get help from the bot
      /3./clear - to clear the previous conversation
      """


    await message.reply("Hi! I am EcoBot 🤖. I am here to help you to be more eco-friendly.")



#main code for the chatGpt
@dp.message_handler()
async def chatgpt(message: types.Message):
    ''' this handler will recieve the message and send the response from the openai key'''
    print(f'>>> User:\n\t{message.text}')
    response = openai.ChatCompletion.create(
        model=model_name,
        messages=[
            {"role": "system", "content":reference.response or "Hello! im EcoBot, I'm here to help you to be more eco-friendly."},
              {"role": "user", "content": message.text}],
    )
    reference.response=response['choices'][0]['message']['content']
    print(f'>>> ChatGpt:\n\t{reference.response}')
    await bot.send_message(chat_id=message.chat.id, text=reference.response)

if __name__=="__main__":
    executor.start_polling(dp, skip_updates=True)