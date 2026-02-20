import telebot
import random
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Токен, полученный от BotFather
TOKEN = '8275398370:AAG5jeIxbOVqKXJGdlkf-hXGNt43fPDkKec'
bot = telebot.TeleBot(TOKEN)

# Списки космических названий (юпитерская тематика)
planet_names = [
    "Юпитер", "Сатурн", "Марс", "Венера", "Меркурий",
    "Уран", "Нептун", "Плутон", "Церера", "Эрида"
]

jupiter_team_names = [
    "Алые Ветры", "Галилеева Стража", "Циклоны", "Эгида",
    "Дети Юпитера", "Штормовые Глаза", "Орлы Юпитера",
    "Повелители Колец", "Тёмная Европа", "Вихри Ио",
    "Глубинные Штормы", "Когорта Громовержца"
]

cosmic_objects = [
    "Квазар", "Пульсар", "Магнетар", "Чёрная дыра",
    "Туманность Ориона", "Галактика Андромеда", "Млечный Путь",
    "Сверхновая", "Красный гигант", "Белый карлик"
]

# Приветственное сообщение с клавиатурой
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Создаём inline-кнопки
    markup = InlineKeyboardMarkup()
    btn1 = InlineKeyboardButton("🎲 Случайное число", callback_data="random_num")
    btn2 = InlineKeyboardButton("🚀 Космическое имя", callback_data="random_name")
    btn3 = InlineKeyboardButton("🌌 Название команды", callback_data="team_name")
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "🪐 *Добро пожаловать в космический рандомайзер!*\n\n"
        "Я бот, вдохновлённый Юпитером и глубинами космоса. "
        "Выбирай, что хочешь сгенерировать:",
        parse_mode="Markdown",
        reply_markup=markup
    )

# Обработка нажатий на inline-кнопки
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "random_num":
        # Генерация случайного числа от 1 до 100 (можно изменить)
        num = random.randint(1, 100)
        bot.send_message(call.message.chat.id, f"🎲 *Случайное число:* {num}", parse_mode="Markdown")

    elif call.data == "random_name":
        # Случайное космическое название (планета/объект)
        name = random.choice(planet_names + cosmic_objects)
        bot.send_message(call.message.chat.id, f"🌠 *Космический объект:* {name}", parse_mode="Markdown")

    elif call.data == "team_name":
        # Случайное название команды из юпитерского списка
        team = random.choice(jupiter_team_names)
        bot.send_message(call.message.chat.id, f"👥 *Название команды:* {team}", parse_mode="Markdown")

# Также можно использовать обычные текстовые команды
@bot.message_handler(commands=['rand'])
def cmd_random(message):
    try:
        # Формат: /rand мин макс
        parts = message.text.split()
        if len(parts) == 3:
            min_val = int(parts[1])
            max_val = int(parts[2])
            num = random.randint(min_val, max_val)
            bot.reply_to(message, f"🎲 Случайное число от {min_val} до {max_val}: {num}")
        else:
            bot.reply_to(message, "Использование: /rand <мин> <макс>\nНапример: /rand 1 100")
    except ValueError:
        bot.reply_to(message, "Ошибка: введите два целых числа.")

@bot.message_handler(commands=['team'])
def cmd_team(message):
    team = random.choice(jupiter_team_names)
    bot.reply_to(message, f"🚀 Ваша космическая команда: *{team}*", parse_mode="Markdown")

@bot.message_handler(commands=['planet'])
def cmd_planet(message):
    planet = random.choice(planet_names)
    bot.reply_to(message, f"🪐 Ваша планета: *{planet}*", parse_mode="Markdown")

# Запуск бота
if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()