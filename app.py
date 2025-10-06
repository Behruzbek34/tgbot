import telebot

bot = telebot.TeleBot("8119449234:AAFxMDeFjDZduMC5VsFsrJ33K_xPtEqHx84")

CHANNEL_ID = "@aslamboieditt"  # Masalan: @behruzdev
ADMIN_ID = 123456789  # (o'zingizning Telegram ID raqamingizni yozing)

# /start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id
    if not is_subscribed(user_id):
        markup = telebot.types.InlineKeyboardMarkup()
        btn1 = telebot.types.InlineKeyboardButton("🔔 Kanalga obuna bo‘lish", url=f"https://t.me/{CHANNEL_ID[1:]}")
        btn2 = telebot.types.InlineKeyboardButton("✅ Tekshirish", callback_data="check_sub")
        markup.add(btn1)
        markup.add(btn2)
        bot.send_message(user_id, "⚠️ Iltimos, botdan foydalanish uchun kanalga obuna bo‘ling!", reply_markup=markup)
    else:
        show_main_menu(user_id)

# Obuna tekshirish
def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

# Tugma bosilganda
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "check_sub":
        if is_subscribed(call.from_user.id):
            show_main_menu(call.from_user.id)
        else:
            bot.answer_callback_query(call.id, "❌ Hali obuna bo‘lmagansiz!")

# Asosiy menyu (chatdagi tugmalar)
def show_main_menu(user_id):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = telebot.types.KeyboardButton("ℹ️ Ma’lumot")
    btn2 = telebot.types.KeyboardButton("📩 Admin bilan aloqa")
    btn3 = telebot.types.KeyboardButton("📊 Statistika")
    markup.add(btn1, btn2)
    markup.add(btn3)
    bot.send_message(user_id, "✅ Botdan foydalanishingiz mumkin!", reply_markup=markup)

# Oddiy xabarlar uchun
@bot.message_handler(func=lambda message: True)
def reply(message):
    if message.text == "ℹ️ Ma’lumot":
        bot.send_message(message.chat.id, "Bu bot sizni kanalga obuna bo‘lganingizni tekshiradi 💡")
    elif message.text == "📩 Admin bilan aloqa":
        bot.send_message(message.chat.id, "Admin: @behruzdev")
    elif message.text == "📊 Statistika":
        bot.send_message(message.chat.id, "Foydalanuvchilar soni hozircha: 1️⃣")
    else:
        bot.send_message(message.chat.id, "Tugmalardan birini tanlang 👇")

print("✅ Bot ishga tushdi!")
bot.infinity_polling()
