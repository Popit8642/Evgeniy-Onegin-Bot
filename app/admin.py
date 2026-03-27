from aiogram import F, Router
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, Message

router = Router()

from database.models import Users, Broadcast
from database.database_main import session_factory
from Evgeniy_OneginBot import bot
from database.orm import is_admin

cheat_sostoyanie = True


class BroadcastState(StatesGroup):
    waiting_for_broadcast_text = State()

def admin_panel():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Статистика", callback_data="stats")],
        [InlineKeyboardButton(text="Рассылка", callback_data="broadcast")],
        [InlineKeyboardButton(text="Доп. настройки", callback_data="settings")],
    ])
    return keyboard

def back_menu_and_clear_state():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Назад", callback_data="back_and_clear_state")]
    ])
    return keyboard

def back_menu():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Назад", callback_data="back_panel")],
    ])
    return keyboard

def back_menu_cheat():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Назад", callback_data="back_panel_cheat")],
    ])
    return keyboard

def dop_settings():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Читерский мод", callback_data="cheat")],
        [InlineKeyboardButton(text="Назад", callback_data="back_panel")]
    ])
    return keyboard

def cheat_settings_on_off():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="ON🟩", callback_data="cheat_on"),
         InlineKeyboardButton(text="OFF🟥", callback_data="cheat_off")],
        [InlineKeyboardButton(text="Назад", callback_data="back_panel")]
    ])
    return keyboard

@router.message(Command("admin_panel"))
async def owner_panel(message: Message):
    if not is_admin(message.from_user.id):
        await message.answer("У вас нету доступа к данной команде.")
        return
    await message.answer(f"Добро пожаловать, @{message.from_user.username}. Это панель управления ботом. Уровень: Владелец", reply_markup=admin_panel())

@router.callback_query(F.data == "back_panel")
async def back_to_main(callback: CallbackQuery):
    await callback.message.edit_text(f"Добро пожаловать, {callback.from_user.username}. Это панель управления ботом. Уровень: Владелец", reply_markup=admin_panel())
    await callback.answer()

@router.callback_query(F.data == "stats")
async def process_stats(callback: CallbackQuery):
    with session_factory() as session:
        total_users = session.query(Users).count()
        active_users = session.query(Users).filter(Users.active_broadcast == True).count()
        session.close()

    text = f"Статистика:\n\nВсего пользователей: {total_users}\nАктивных пользователей: {active_users}"
    await callback.message.edit_text(text=text, reply_markup=back_menu())
    await callback.answer()

@router.callback_query(F.data == "settings")
async def process_settings(callback: CallbackQuery):
    await callback.message.edit_text("Дополнительные настройки:", reply_markup=dop_settings())
    await callback.answer()

@router.callback_query(F.data == "cheat")
async def cheat_settings(callback: CallbackQuery):
    await callback.message.edit_text(f"""'Читерский режим' позволяет видеть роли играющих в 'Шпиона'. Роли будут присылаться вам.

Состояние читов: {"Включены🟩" if cheat_sostoyanie else "Выключены🟥"}""", reply_markup=cheat_settings_on_off())
    await callback.answer()

@router.callback_query(F.data == "cheat_on")
async def cheat_on(callback: CallbackQuery):
    global cheat_sostoyanie
    cheat_sostoyanie = True
    await callback.message.edit_text("Читы успешно включены.", reply_markup=back_menu_cheat())
    await callback.answer()

@router.callback_query(F.data == "cheat_off")
async def cheat_off(callback: CallbackQuery):
    global cheat_sostoyanie
    cheat_sostoyanie = False
    await callback.message.edit_text("Читы успешно выключены.", reply_markup=back_menu_cheat())
    await callback.answer()

@router.callback_query(F.data == "back_panel_cheat")
async def back_panel_cheat(callback: CallbackQuery):
    await callback.message.edit_text(f"""'Читерский режим' позволяет видеть роли играющих в 'Шпиона'. Роли будут присылаться вам.

Состояние читов: {"Включены🟩" if cheat_sostoyanie else "Выключены🟥"}""", reply_markup=cheat_settings_on_off())

@router.callback_query(F.data == "broadcast")
async def process_broadcast(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Введите текст для рассылки:", reply_markup=back_menu_and_clear_state())
    await state.set_state(BroadcastState.waiting_for_broadcast_text)
    await callback.answer()

@router.message(BroadcastState.waiting_for_broadcast_text)
async def handle_broadcast_text(message: Message, state: FSMContext):
    with session_factory() as session:
        broadcast_text = message.text
        users_list = session.query(Users).filter(Users.active_broadcast == True).all()
        count = 0
        for user in users_list:
            try:
                await bot.send_message(chat_id=user.telegram_id, text=broadcast_text)
                count += 1
            except Exception as e:
                print(f"[ERROR] Ошибка отправки сообщения {user.telegram_id}: {e}")
        
        new_broadcast = Broadcast(message=broadcast_text)
        session.add(new_broadcast)
        session.commit()
        session.close()
    await message.answer(f"Рассылка завершена! Сообщение отправлено {count} пользователям", reply_markup=back_menu())
    await state.clear()