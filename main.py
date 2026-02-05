from pyrogram import Client, filters
import settings, keyboards
from Sqlite import Database
import random

from settings import information

db = Database()

bot = Client(
    bot_token=settings.BOT_TOKEN,
    api_id=settings.API_ID,
    api_hash=settings.API_HASH,
    name="bot"
)

photos = [
    "https://images.unsplash.com/photo-1451187580459-43490279c0fa"
]

def button_filter(button):
   async def func(_, __, msg):
       return msg.text == button.text
   return filters.create(func, "ButtonFilter", button=button)

@bot.on_message(filters.command("start"))
async def start(client, message):
    user = message.from_user
    db.add_user(user.id, user.username, user.first_name)
    await message.reply_text(f"Hello, {user.first_name}! 👋\n\n"
    f"It's great to see you here! You're joining our community of amazing people.\n\n"
    f"Feel free to explore and let me know how I can help you today!", reply_markup=keyboards.menu)

@bot.on_message(filters.command("stats") | button_filter(keyboards.btn_stats))
async def stats(client, message):
    total = db.count_users()
    await message.reply_text(f"📊 **Community Stats**\n\n"
    f"Wow! Our family has grown to **{total} members**!\n"
    f"Thanks for being part of this journey! 🚀")

@bot.on_message(filters.command("tools") | button_filter(keyboards.btn_tools))
async def tools(client, message):
    await message.reply_photo(
        photo=random.choice(photos),
        caption=f"Hello, {message.from_user.first_name}! 👋\n\n"
                "Welcome to our bot!\n"
                "Choose an action below:", reply_markup=keyboards.AI
    )

@bot.on_message(filters.command("info") | button_filter(keyboards.btn_info))
async def info(client, message):
    await message.reply_text(information)

bot.run()