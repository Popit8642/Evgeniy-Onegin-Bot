import random
from aiogram.filters import Command
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

router = Router()

import app.keyboards_spy as kb_spy
import app.config as cf
from app.admin import bot, cheat_sostoyanie

# переменные
spy = -1
current_player = 0
total_players = 0
chat_id_admin = 123


@router.message(Command("switch_to_spy"))
async def cmd_switch_to_spy(message: Message):
    await message.reply('Вы сменили режим "Основной" на "Шпион"', reply_markup=kb_spy.main_spy)
    
@router.message(F.text == "Письмо")
async def cmd_pismo(message: Message):
    await message.answer(cf.pismo_onegina)
    
@router.message(F.text == "Об Онегине Шпионе")
async def cmd_about_onegin(message: Message):
    await message.answer("""Евгений Онегин представляет собой игру 'Шпион'.
Он называет случайного персонажа из списка, который содержится в его голове. Перед показом персонажа игрокам список слов перемешивается, а затем выбирается рандомно.""")
    
@router.message(F.text == "Дядя")
async def cmd_dyadya(message: Message):
    await message.answer(cf.dyadya)
    
@router.message(F.text == "Начать дуэль")
async def cmd_text_duel(message: Message):
    await message.reply("""Печальной жертвой Ленский пал...
                        
Выберите тему дуэли:""", reply_markup=kb_spy.tema_duel)
    
@router.callback_query(F.data == "politika")
async def cmd_politika(callback: CallbackQuery):
    await callback.answer()
    random.shuffle(cf.politota_characters)
    global role_no_spy
    role_no_spy = random.choice(cf.politota_characters)

    await callback.message.edit_text('''Выбрана тема "Политика".
...

Выберите количество игроков:''', reply_markup=kb_spy.kolvo_igrokov)
    
@router.callback_query(F.data == "clash")
async def cmd_politika(callback: CallbackQuery):
    await callback.answer()
    random.shuffle(cf.clash_royal_characters)
    global role_no_spy
    role_no_spy = random.choice(cf.clash_royal_characters)

    await callback.message.edit_text('''Выбрана тема "Клеш рояль".
Затеи хитрости презрения...

Выберите количество игроков:''', reply_markup=kb_spy.kolvo_igrokov)

@router.callback_query(F.data == "personaji")
async def cmd_politika(callback: CallbackQuery):
    await callback.answer()
    random.shuffle(cf.personaji_characters)
    global role_no_spy
    role_no_spy = random.choice(cf.personaji_characters)

    await callback.message.edit_text('''Выбрана тема "Персонажи".
Какому злобному веселью, быть может, повод подаю!

Выберите количество игроков:''', reply_markup=kb_spy.kolvo_igrokov)
    
@router.callback_query(F.data == "all")
async def cmd_politika(callback: CallbackQuery):
    await callback.answer()
    random.shuffle(cf.all_characters)
    global role_no_spy
    role_no_spy = random.choice(cf.all_characters)

    await callback.message.edit_text('''Выбрана тема "Всё сразу".
А вы любите пожестче, судари.

Выберите количество игроков:''', reply_markup=kb_spy.kolvo_igrokov)
    
@router.callback_query(F.data == "three")
async def cmd_three(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 3
    spy = random.randint(0, 2)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)
    
@router.callback_query(F.data == "four")
async def cmd_four(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 4
    spy = random.randint(0, 3)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)
    
@router.callback_query(F.data == "five")
async def cmd_five(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 5
    spy = random.randint(0, 4)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)

@router.callback_query(F.data == "six")
async def cmd_six(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 6
    spy = random.randint(0, 5)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)
    
@router.callback_query(F.data == "seven")
async def cmd_six(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 7
    spy = random.randint(0, 6)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)
    
@router.callback_query(F.data == "eight")
async def cmd_six(callback: CallbackQuery):
    callback.answer()
    global total_players, spy, current_player
    total_players = 8
    spy = random.randint(0, 7)
    current_player = 0

    await callback.message.edit_text(f"""Выбрано количество игроков: {total_players}. Дуэль начата!

Сударь 1, нажмите кнопку""", reply_markup=kb_spy.show)
    
@router.callback_query(F.data == "show")
async def cmd_show(callback: CallbackQuery):
    await callback.answer()
    global current_player

    if current_player == spy:
        role = "Шпион"
    else:
        role = f"{role_no_spy}"

    await callback.message.edit_text(f"Сударь {current_player + 1}, ваша роль: {role}", reply_markup=kb_spy.hide)
    if cheat_sostoyanie:
        await bot.send_message(chat_id=chat_id_admin, text=f"Сударь {current_player + 1}: {role}")

@router.callback_query(F.data == "hide")
async def cmd_hide(callback: CallbackQuery):
    global current_player
    await callback.answer()
    current_player += 1

    if current_player < total_players:
        await callback.message.edit_text(f"Сударь {current_player + 1}, нажмите кнопку", reply_markup=kb_spy.show)
    else:
        await callback.message.edit_text("""А между тем притворным хладом
Вооружать и речь и взор...

Удачной дуэли, судари!""")