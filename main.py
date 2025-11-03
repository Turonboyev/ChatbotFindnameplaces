from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "8234965629:AAEbXqtMIW565k0HxFzO2cQg8mSVS1BG8hc"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

uzbek_places = [
    "Toshkent", "Samarqand", "Buxoro", "Xiva", "Andijon", "Namangan",
    "Farg'ona", "Navoiy", "Xorazm", "Qashqadaryo", "Surxondaryo",
    "Jizzax", "Sirdaryo", "Qoraqalpog'iston", "Urganch", "Qo'qon",
    "Nukus", "Termiz", "Yangiobod", "Shahrisabz", "Marg‘ilon", "Rishton"
]

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.reply("👋 Salom! Matndagi joy nomlarini aniqlay olaman. Matn yuboring:")

@dp.message_handler()
async def find_places(message: types.Message):
    user_text = message.text.lower()
    found_places = []

    for place in uzbek_places:
        if place.lower() in user_text:
            found_places.append(place)

    if found_places:
        response = "\n".join(found_places)
    else:
        response = "❌ Matnda joy nomi topilmadi."

    await message.reply(f"🌍 Topilgan joy nomlari:\n{response}")

if __name__ == "__main__":
    print("🤖 Bot ishga tushmoqda...")
    executor.start_polling(dp, skip_updates=True)
