import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

BOT_TOKEN = "8223385508:AAEwNSQLjnfBFy3QOFmL49AzZzQWDTZKnlM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Балансы пользователей
user_balances = {}
user_stats = {}

# Клавиатура казино
casino_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎰 Испытать удачу"), KeyboardButton(text="💰 Мой баланс")],
        [KeyboardButton(text="📊 Статистика"), KeyboardButton(text="🎯 Купить BIK")],
        [KeyboardButton(text="❓ Помощь")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    
    if user_id not in user_balances:
        user_balances[user_id] = 100  # Стартовый баланс
        user_stats[user_id] = {'wins': 0, 'losses': 0, 'total_played': 0}
    
    await message.answer(
        f"🎰 Добро пожаловать в BIK Casino! 🎰\n\n"
        f"💰 Ваш баланс: {user_balances[user_id]} BIK\n"
        f"🎯 Ставка: 100 BIK\n\n"
        f"Выберите действие:",
        reply_markup=casino_keyboard
    )

@dp.message(lambda message: message.text == "🎰 Испытать удачу")
async def try_luck(message: types.Message):
    user_id = message.from_user.id
    balance = user_balances[user_id]
    
    if balance < 100:
        await message.answer(
            f"❌ Недостаточно BIK для ставки!\n"
            f"Нужно: 100 BIK\n"
            f"У вас: {balance} BIK\n\n"
            f"Пополните баланс!",
            reply_markup=casino_keyboard
        )
        return
    
    # Снимаем ставку
    user_balances[user_id] -= 100
    user_stats[user_id]['total_played'] += 1
    
    await message.answer("🎰 Крутим барабаны...")
    await asyncio.sleep(2)
    
    # СЛУЧАЙНЫЙ ШАНС С ТВОЕЙ ЛОГИКОЙ
    chance = random.randint(1, 100)
    
    if chance <= 5:  # 5% шанс ДЖЕКПОТА
        win_amount = random.randint(500, 1000)
        user_balances[user_id] += win_amount
        user_stats[user_id]['wins'] += 1
        
        await message.answer(
            f"🎊 🎊 🎊 ДЖЕКПОТ! 🎊 🎊 🎊\n"
            f"💰 Вы выиграли: {win_amount} BIK!\n"
            f"💳 Теперь у вас: {user_balances[user_id]} BIK\n"
            f"🎯 Следующая ставка: 100 BIK",
            reply_markup=casino_keyboard
        )
        
    elif chance <= 40:  # 35% шанс ВЫИГРЫША
        win_amount = random.randint(120, 300)
        user_balances[user_id] += win_amount
        user_stats[user_id]['wins'] += 1
        
        await message.answer(
            f"🎉 Поздравляем! Вы выиграли! 🎉\n"
            f"💰 +{win_amount} BIK\n"
            f"💳 Баланс: {user_balances[user_id]} BIK",
            reply_markup=casino_keyboard
        )
        
    elif chance <= 70:  # 30% шанс НИЧЬЕЙ
        user_balances[user_id] += 100  # Возвращаем ставку
        
        await message.answer(
            f"➖ Ничья! Ставка возвращена.\n"
            f"💳 Баланс: {user_balances[user_id]} BIK",
            reply_markup=casino_keyboard
        )
        
    else:  # 30% шанс ПРОИГРЫША
        # ТВОЯ ЛОГИКА С ДОПОЛНИТЕЛЬНЫМ ПРОИГРЫШЕМ
        if balance > 200:  # Если баланс больше 200 - дополнительный проигрыш
            extra_loss = random.randint(20, 80)
            user_balances[user_id] -= extra_loss
            
            user_stats[user_id]['losses'] += 1
            
            await message.answer(
                f"💥 Не повезло! Проигрыш!\n"
                f"📉 Потеряно: 100 BIK (ставка)\n"
                f"💸 Дополнительная потеря: {extra_loss} BIK\n"
                f"💳 Теперь у вас: {user_balances[user_id]} BIK\n\n"
                f"❌ Слишком жадничали!",
                reply_markup=casino_keyboard
            )
        else:
            user_stats[user_id]['losses'] += 1
            
            await message.answer(
                f"💥 Не повезло! Проигрыш!\n"
                f"📉 Потеряно: 100 BIK\n"
                f"💳 Теперь у вас: {user_balances[user_id]} BIK\n\n"
                f"Попробуйте еще раз!",
                reply_markup=casino_keyboard
            )

@dp.message(lambda message: message.text == "💰 Мой баланс")
async def show_balance(message: types.Message):
    user_id = message.from_user.id
    await message.answer(
        f"💳 Ваш баланс: {user_balances[user_id]} BIK\n"
        f"🎯 Ставка: 100 BIK",
        reply_markup=casino_keyboard
    )

@dp.message(lambda message: message.text == "📊 Статистика")
async def show_stats(message: types.Message):
    user_id = message.from_user.id
    stats = user_stats[user_id]
    
    total_games = stats['total_played']
    if total_games > 0:
        win_rate = (stats['wins'] / total_games) * 100
    else:
        win_rate = 0
    
    await message.answer(
        f"📊 Ваша статистика:\n"
        f"🎮 Всего игр: {total_games}\n"
        f"✅ Побед: {stats['wins']}\n"
        f"❌ Поражений: {stats['losses']}\n"
        f"📈 Процент побед: {win_rate:.1f}%\n"
        f"💰 Текущий баланс: {user_balances[user_id]} BIK",
        reply_markup=casino_keyboard
    )

@dp.message(lambda message: message.text == "🎯 Купить BIK")
async def buy_bik(message: types.Message):
    user_id = message.from_user.id
    
    # Простая система покупки
    user_balances[user_id] += 200
    await message.answer(
        f"✅ Куплено 200 BIK!\n"
        f"💳 Теперь у вас: {user_balances[user_id]} BIK\n\n"
        f"Удачи в игре! 🎰",
        reply_markup=casino_keyboard
    )

@dp.message(lambda message: message.text == "❓ Помощь")
async def show_help(message: types.Message):
    help_text = """
🎰 **BIK Casino - Правила** 🎰

💰 **Баланс:** Начальный - 100 BIK
🎯 **Ставка:** 100 BIK за игру

**Шансы:**
🎊 ДЖЕКПОТ (5%) - 500-1000 BIK
🎉 Выигрыш (35%) - 120-300 BIK  
➖ Ничья (30%) - возврат ставки
💥 Проигрыш (30%) - потеря ставки

**Особенности:**
• При балансе > 200 BIK есть риск дополнительных потерь
• Следите за статистикой
• Можно докупить BIK

**Удачи!** 🍀
"""
    await message.answer(help_text, reply_markup=casino_keyboard)

@dp.message(Command("admin"))
async def admin_panel(message: types.Message):
    user_id = message.from_user.id
    # Простая админка для теста
    user_balances[user_id] = 1000
    await message.answer(
        "🛠 Админ-панель активирована!\n"
        "💰 Баланс установлен: 1000 BIK\n"
        "Удачи в казино! 🎰",
        reply_markup=casino_keyboard
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("Бот-казино запущен! 🎰")
    asyncio.run(main())
