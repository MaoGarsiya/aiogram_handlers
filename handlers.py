from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

import keyboards
from states import Calculator, Numbers

router = Router()


# Команда /on показывает все команды, можно выбрать любую
@router.message(Command("on"))
async def show_commands(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Выберите команду:", reply_markup=keyboards.commands_keyboard())


# Задание 1
@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Выберите действие", reply_markup=keyboards.start_keyboard())


# Задание 2
@router.message(Command("colors"))
async def colors(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Выберите цвет:", reply_markup=keyboards.colors_keyboard())


# Задание 3. Калькулятор
@router.message(Command("calculator"))
async def calculator(message: Message, state: FSMContext):
    await state.set_state(Calculator.first_number)
    await message.answer("Введите первое число:")


@router.message(Calculator.first_number, F.text)
async def get_first_number(message: Message, state: FSMContext):
    try:
        number = float(message.text.replace(",", "."))
    except ValueError:
        await message.answer("Введите корректное число!")
        return

    await state.update_data(first=number)
    await state.set_state(Calculator.second_number)
    await message.answer("Введите второе число:")


@router.message(Calculator.second_number, F.text)
async def get_second_number(message: Message, state: FSMContext):
    try:
        number = float(message.text.replace(",", "."))
    except ValueError:
        await message.answer("Введите корректное число!")
        return

    await state.update_data(second=number)
    await state.set_state(Calculator.operation)
    await message.answer("Выберите оператор:", reply_markup=keyboards.operations_keyboard())


@router.callback_query(Calculator.operation, F.data.startswith("calc_"))
async def calculate(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    first = data["first"]
    second = data["second"]
    action = callback.data.replace("calc_", "")

    if action == "add":
        sign = "+"
        result = first + second
    elif action == "subtract":
        sign = "-"
        result = first - second
    elif action == "multiply":
        sign = "*"
        result = first * second
    else:
        sign = "/"
        if second == 0:
            await callback.message.answer("На ноль делить нельзя!")
            await callback.answer()
            await state.clear()
            return
        result = first / second

    await callback.message.answer(f"{first:g} {sign} {second:g} = {result:g}")
    await callback.answer()
    await state.clear()


# Задание 4. Случайные числа
@router.message(Command("numbers"))
async def numbers(message: Message, state: FSMContext):
    await state.set_state(Numbers.count)
    await message.answer("Введите количество кнопок (от 1 до 50):")


@router.message(Numbers.count, F.text)
async def get_count(message: Message, state: FSMContext):
    try:
        count = int(message.text)
    except ValueError:
        await message.answer("Введите целое число!")
        return

    if count < 1 or count > 50:
        await message.answer("Введите число от 1 до 50!")
        return

    await message.answer(f"Количество кнопок: {count}", reply_markup=keyboards.numbers_keyboard(count))
    await state.clear()


@router.callback_query(F.data.startswith("random_"))
async def random_button(callback: CallbackQuery):
    number = callback.data.replace("random_", "")
    await callback.message.answer(f"Вы выбрали число {number}.")
    await callback.answer()


# Задание 5. Языки программирования
@router.message(Command("language"))
async def language(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Выберите язык программирования", reply_markup=keyboards.languages_keyboard())


@router.callback_query(F.data.startswith("lang_"))
async def choose_language(callback: CallbackQuery):
    name = callback.data.replace("lang_", "")
    await callback.message.answer(f"Вы выбрали {name}.")
    await callback.answer()


# Задание 6. Кнопки от 1 до 6
@router.message(Command("buttons"))
async def buttons(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Выберите кнопку:", reply_markup=keyboards.buttons_keyboard())


@router.callback_query(F.data.startswith("number_"))
async def number_button(callback: CallbackQuery):
    number = callback.data.replace("number_", "")
    await callback.message.answer(f"Вы нажали на кнопку {number}.")
    await callback.answer()


# Задание 7. Навигация
@router.message(Command("navigation"))
async def navigation(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Навигация:", reply_markup=keyboards.navigation_keyboard())


@router.callback_query(F.data == "nav_back")
async def nav_back(callback: CallbackQuery):
    await callback.message.answer("Предыдущая страница")
    await callback.answer()


@router.callback_query(F.data == "nav_home")
async def nav_home(callback: CallbackQuery):
    await callback.message.answer("Главная страница")
    await callback.answer()


@router.callback_query(F.data == "nav_forward")
async def nav_forward(callback: CallbackQuery):
    await callback.message.answer("Следующая страница")
    await callback.answer()


# Кнопки обычной клавиатуры (задания 1 и 2)
@router.message(F.text == "Привет")
async def hello(message: Message):
    await message.answer("Привет!")


@router.message(F.text == "Пока")
async def bye(message: Message):
    await message.answer("Пока!")


@router.message(F.text == "Как дела?")
async def how_are_you(message: Message):
    await message.answer("Отлично, спасибо!")


@router.message(F.text.in_(["Красный", "Зелёный", "Синий"]))
async def choose_color(message: Message):
    await message.answer(f"Вы выбрали цвет: {message.text}")
