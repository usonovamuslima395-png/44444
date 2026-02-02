import telebot
from telebot import types
from deep_translator import GoogleTranslator
import random

# 🔑 Токен твоего бота
TOKEN = "7811491198:AAF0l5DQsfYQ766X_gjIjm5uXsa5uTUqdDg"
bot = telebot.TeleBot(TOKEN)

# Состояния пользователя
user_state = {}
secret_numbers = {}

# --- Главное меню ---
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🇷🇺➡️🇸🇦 Переводчик")
    btn2 = types.KeyboardButton("🇸🇦➡️🇷🇺 Переводчик")
    btn3 = types.KeyboardButton("📖 Перевод истории")
    btn4 = types.KeyboardButton("🎮 Угадай число")
    btn5 = types.KeyboardButton("ℹ️ Помощь")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5)
    return markup

# --- Кнопка Назад ---
def back_button():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton("🔙 Назад в меню")
    markup.add(btn)
    return markup

# --- /start ---
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет! Я — бот переводчик и немного игрок 😄\n\nВыбери действие ниже 👇",
        reply_markup=main_menu()
    )

# --- 🇷🇺➡️🇸🇦 Перевод ---
@bot.message_handler(func=lambda m: m.text == "🇷🇺➡️🇸🇦 Переводчик")
def start_ru_to_ar(message):
    user_state[message.chat.id] = "ru_to_ar"
    bot.send_message(message.chat.id, "✍️ Напиши текст на русском — я переведу его на арабский.", reply_markup=back_button())

# --- 🇸🇦➡️🇷🇺 Перевод ---
@bot.message_handler(func=lambda m: m.text == "🇸🇦➡️🇷🇺 Переводчик")
def start_ar_to_ru(message):
    user_state[message.chat.id] = "ar_to_ru"
    bot.send_message(message.chat.id, "🕌 Напиши текст на арабском — я переведу его на русский.", reply_markup=back_button())

# --- Перевод истории ---
@bot.message_handler(func=lambda m: m.text == "📖 Перевод истории")
def start_story_translator(message):
    user_state[message.chat.id] = "story"
    bot.send_message(message.chat.id, "📚 Отправь длинный текст (историю), я переведу её полностью на арабский.", reply_markup=back_button())

# --- Угадай число ---
@bot.message_handler(func=lambda m: m.text == "🎮 Угадай число")
def guess_game(message):
    secret_numbers[message.chat.id] = random.randint(1, 10)
    user_state[message.chat.id] = "guess"
    bot.send_message(message.chat.id, "🎲 Я загадал число от 1 до 10. Попробуй угадать!", reply_markup=back_button())

# --- Помощь ---
@bot.message_handler(func=lambda m: m.text == "ℹ️ Помощь")
def help_message(message):
    text = (
        "📘 <b>Помощь по боту:</b>\n\n"
        "🇷🇺➡️🇸🇦 — переводит текст с <b>русского на арабский</b>.\n"
        "🇸🇦➡️🇷🇺 — переводит с <b>арабского на русский</b>.\n"
        "📖 — можно отправить длинный текст или историю для перевода.\n"
        "🎮 — игра 'Угадай число' от 1 до 10.\n\n"
        "🔙 — всегда возвращает тебя в главное меню.\n\n"
        "💡 Просто выбирай нужную кнопку и следуй инструкции!"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=main_menu())

# --- Назад в меню ---
@bot.message_handler(func=lambda m: m.text == "🔙 Назад в меню")
def back_to_menu(message):
    user_state[message.chat.id] = None
    bot.send_message(message.chat.id, "📋 Главное меню:", reply_markup=main_menu())

# --- Обработка сообщений ---
@bot.message_handler(func=lambda m: True)
def handle_text(message):
    state = user_state.get(message.chat.id)

    # 🇷🇺➡️🇸🇦
    if state == "ru_to_ar":
        text = message.text
        try:
            translated = GoogleTranslator(source='ru', target='ar').translate(text)
            bot.send_message(message.chat.id, f"🔁 Перевод на арабский:\n\n{translated}")
        except Exception as e:
            bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {e}")

    # 🇸🇦➡️🇷🇺
    elif state == "ar_to_ru":
        text = message.text
        try:
            translated = GoogleTranslator(source='ar', target='ru').translate(text)
            bot.send_message(message.chat.id, f"🔁 Перевод на русский:\n\n{translated}")
        except Exception as e:
            bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {e}")

    # 📖 Перевод истории
    elif state == "story":
        text = message.text
        try:
            translated = GoogleTranslator(source='auto', target='ar').translate(text)
            bot.send_message(message.chat.id, f"📖 Переведённая история:\n\n{translated}")
        except Exception as e:
            bot.send_message(message.chat.id, f"⚠️ Ошибка перевода: {e}")

    # 🎮 Угадай число
    elif state == "guess":
        try:
            guess = int(message.text)
            secret = secret_numbers.get(message.chat.id)
            if guess == secret:
                bot.send_message(message.chat.id, "🎉 Правильно! Молодец!")
                user_state[message.chat.id] = None
                bot.send_message(message.chat.id, "📋 Главное меню:", reply_markup=main_menu())
            elif guess < secret:
                bot.send_message(message.chat.id, "🔼 Моё число больше!")
            else:
                bot.send_message(message.chat.id, "🔽 Моё число меньше!")
        except ValueError:
            bot.send_message(message.chat.id, "❗ Введи число от 1 до 10.")
    else:
        bot.send_message(message.chat.id, "👇 Выбери действие из меню:", reply_markup=main_menu())

# --- Запуск ---
print("✅ Бот запущен и готов к работе!")
bot.polling(none_stop=True, interval=0, timeout=20)
