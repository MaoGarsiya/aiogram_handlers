from aiogram.fsm.state import State, StatesGroup


class Calculator(StatesGroup):
    first_number = State()
    second_number = State()
    operation = State()


class Numbers(StatesGroup):
    count = State()
