import telebot
from telebot import types
import random

TOKEN = "8975261311:AAHtFuV35Dc7SqLLyGr4qysedQDTIwq1omg"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    markup.row(
        types.InlineKeyboardButton("🎲 فرد", callback_data="odd"),
        types.InlineKeyboardButton("🎲 زوج", callback_data="even")
    )

    bot.send_message(
        message.chat.id,
        "به بازی تاس خوش اومدی!\n\nحدس بزن عدد تاس فرد میشه یا زوج؟",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def game(call):
    bot.answer_callback_query(call.id)

    dice = random.randint(1, 6)

    if call.data == "odd":
        guess = "فرد"
        win = dice % 2 == 1
    else:
        guess = "زوج"
        win = dice % 2 == 0

    bot.send_dice(call.message.chat.id)

    if win:
        text = f"""🎲 عدد تاس: {dice}

✅ حدس شما: {guess}

🎉 تبریک! درست حدس زدی."""
    else:
        text = f"""🎲 عدد تاس: {dice}

❌ حدس شما: {guess}

😔 متأسفانه اشتباه حدس زدی."""

    bot.send_message(call.message.chat.id, text)

print("Bot Started...")
bot.infinity_polling()