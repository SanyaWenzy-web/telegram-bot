from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from pyrogram import emoji

btn_info = KeyboardButton(f'{emoji.INFORMATION}  Info')
btn_stats = KeyboardButton(f'{emoji.BAR_CHART}  Stats')
btn_tools = KeyboardButton(f'{emoji.HAMMER_AND_WRENCH}  Tools')

menu = ReplyKeyboardMarkup(
    keyboard=[
        [btn_stats, btn_info, btn_tools]
    ],
    resize_keyboard=True
)

AI = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.TECHNOLOGIST_LIGHT_SKIN_TONE}AI Photo', callback_data='start_AI')],
])