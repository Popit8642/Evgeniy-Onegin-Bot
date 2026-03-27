from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup

main_spy = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Начать дуэль")],
                                     [KeyboardButton(text="Об Онегине Шпионе")],
                                     [KeyboardButton(text="Письмо"),
                                      KeyboardButton(text="Дядя")]],
                                    resize_keyboard=True)

tema_duel = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Политика", callback_data="politika"),
                                                  InlineKeyboardButton(text="Клешка", callback_data="clash")],
                                                  [InlineKeyboardButton(text="Персонажи", callback_data="personaji"),
                                                  InlineKeyboardButton(text="Всё сразу", callback_data="all")]])

kolvo_igrokov = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="3", callback_data="three"),
                                                       InlineKeyboardButton(text="4", callback_data="four"),
                                                       InlineKeyboardButton(text="5", callback_data="five"),
                                                       InlineKeyboardButton(text="6", callback_data="six"),
                                                       InlineKeyboardButton(text="7", callback_data="seven"),
                                                       InlineKeyboardButton(text="8", callback_data="eight")]])

show = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Показать роль", callback_data="show")]])

hide = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Скрыть роль", callback_data="hide")]])