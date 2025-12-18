from tg_bot import TelegramBot, TelegramSettings
from messages import DANIIL_BIRTHDAY_MESSAGE
from icecream import ic
import asyncio

telegram_settings = TelegramSettings()
tg_bot = TelegramBot(token=telegram_settings.bot_token, chat_id=telegram_settings.kinopolka_group_id)

ic('start')

asyncio.run(tg_bot.send_message(text=DANIIL_BIRTHDAY_MESSAGE))

ic('end')
