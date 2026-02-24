import telebot
from telebot import types

# BU YERGA @BotFather BERGAN TOKENNI YOZING
TOKEN = '8595886098:AAHkEoMD3cyLBsouAOyigUy5u0Qbizcc-_o'
bot = telebot.TeleBot(TOKEN)

# KANALINGIZ ID-SI (Masalan: @anime_uz_time yoki -10012345678)
CHANNELS = ['@anime_uz_time'] 

def check_sub(user_id):
    for channel in CHANNELS:
        status = bot.get_chat_member(chat_id=channel, user_id=user_id).status
        if status == 'left':
            return False
    return True

@bot.message_handler(commands=['start'])
def start(message):
    if check_sub(message.from_user.id):
        # Agar start buyrug'i bilan birga ID kelsa (masalan /start anime1)
        if len(message.text.split()) > 1:
            anime_id = message.text.split()[1]
            bot.send_message(message.chat.id, f"Siz so'ragan anime ID-si: {anime_id}\nTez orada video yuklanadi!")
            # Bu yerda kelajakda bazadan videoni topib yuborish funksiyasi bo'ladi
        else:
            bot.send_message(message.chat.id, "Xush kelibsiz! Anime ko'rish uchun kanaldagi link ustiga bosing.")
    else:
        markup = types.InlineKeyboardMarkup()
        for channel in CHANNELS:
            btn = types.InlineKeyboardButton(text="Obuna bo'lish", url=f"https://t.me/{channel[1:]}")
            markup.add(btn)
        check_btn = types.InlineKeyboardButton(text="✅ Tekshirish", callback_data="check")
        markup.add(check_btn)
        bot.send_message(message.chat.id, "Botdan foydalanish uchun kanalimizga obuna bo'ling!", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check_callback(call):
    if check_sub(call.from_user.id):
        bot.answer_callback_query(call.id, "Rahmat! Endi botdan foydalanishingiz mumkin.")
        bot.edit_message_text("Obuna tasdiqlandi. Animelarni tanlang!", call.message.chat.id, call.message.message_id)
    else:
        bot.answer_callback_query(call.id, "Siz hali a'zo bo'lmadingiz!", show_alert=True)

bot.polling(none_stop=True)
