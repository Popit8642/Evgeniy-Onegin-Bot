from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder

import database.orm as orm


main_main = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Профиль"),
                                           KeyboardButton(text="О Евгение Онегине")],
                                          [KeyboardButton(text="Онегин GPT")],
                                          [KeyboardButton(text="Письмо"),
                                           KeyboardButton(text="Дядя")]],
                                    resize_keyboard=True)

profile = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Прочитанные книги", callback_data="all_books")]])

back = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Назад', callback_data='back')]])

add_book = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Добавить книгу', callback_data='add_book'),
                                                  InlineKeyboardButton(text="Удалить книгу", callback_data="delete_book")],
                                                  [InlineKeyboardButton(text='Назад', callback_data='back')]])

cancel = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='Выйти из режима', callback_data='cancel')]])

def delete_books(tg_id):
    all_list_books = orm.get_l_u_b_f_d(tg_id)
    keyboard = InlineKeyboardBuilder()
    for book in all_list_books:
        keyboard.add(InlineKeyboardButton(text=book.name_book, callback_data=f"book_{book.id}"))
    keyboard.add(InlineKeyboardButton(text="Назад", callback_data="back"))
    return keyboard.adjust(2).as_markup()