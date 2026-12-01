import random

from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)


# Задание 1: Привет / Пока / Как дела?
def start_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет")],
            [KeyboardButton(text="Пока")],
            [KeyboardButton(text="Как дела?")]
        ],
        resize_keyboard=True
    )


# Команда /on показывает эту клавиатуру со всеми командами
def commands_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="/start"), KeyboardButton(text="/colors")],
            [KeyboardButton(text="/calculator"), KeyboardButton(text="/numbers")],
            [KeyboardButton(text="/language"), KeyboardButton(text="/buttons")],
            [KeyboardButton(text="/navigation")]
        ],
        resize_keyboard=True
    )


# Задание 2: цвета
def colors_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Красный"),
                KeyboardButton(text="Зелёный"),
                KeyboardButton(text="Синий")
            ]
        ],
        resize_keyboard=True
    )


# Задание 3: операторы калькулятора
def operations_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="+", callback_data="calc_add"),
                InlineKeyboardButton(text="-", callback_data="calc_subtract"),
                InlineKeyboardButton(text="*", callback_data="calc_multiply"),
                InlineKeyboardButton(text="/", callback_data="calc_divide")
            ]
        ]
    )


# Задание 4: кнопки со случайными числами
def numbers_keyboard(count):
    rows = []
    for i in range(count):
        number = random.randint(1, 1000)
        button = InlineKeyboardButton(text=str(number), callback_data="random_" + str(number))
        rows.append([button])
    return InlineKeyboardMarkup(inline_keyboard=rows)


# Задание 5: языки программирования
def languages_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Python", callback_data="lang_Python")],
            [InlineKeyboardButton(text="Java", callback_data="lang_Java")],
            [InlineKeyboardButton(text="JavaScript", callback_data="lang_JavaScript")]
        ]
    )


# Задание 6: кнопки от 1 до 6, по три в ряд
def buttons_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="1", callback_data="number_1"),
                InlineKeyboardButton(text="2", callback_data="number_2"),
                InlineKeyboardButton(text="3", callback_data="number_3")
            ],
            [
                InlineKeyboardButton(text="4", callback_data="number_4"),
                InlineKeyboardButton(text="5", callback_data="number_5"),
                InlineKeyboardButton(text="6", callback_data="number_6")
            ]
        ]
    )


# Задание 7: навигация
def navigation_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⬅️ Назад", callback_data="nav_back"),
                InlineKeyboardButton(text="🏠 Главная", callback_data="nav_home"),
                InlineKeyboardButton(text="➡️ Вперёд", callback_data="nav_forward")
            ]
        ]
    )
