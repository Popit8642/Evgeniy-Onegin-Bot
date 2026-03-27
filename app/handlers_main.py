from aiogram.filters import CommandStart, Command
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

router = Router()

class Generate(StatesGroup):
    generate_wait = State()

class AddedBook(StatesGroup):
    waiting_for_name = State()
    waiting_for_author = State()

import app.keyboards_main as kb_main
from app.generate_main import onegin_generate
from database.database_main import session_factory
from database.models import Users
import database.orm as orm


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.reply(f"""Без предисловий, сей же час
Позвольте познакомить вас:
Онегин, добрый мой приятель,
Родился на брегах Невы,
Где, может быть, родились вы
Или блистали, мой читатель;
Там некогда гулял и я:
Но вреден север для меня.
...........................

Здравствуй, @{message.from_user.username}. Лондовский dandy вас приветствует. Чего соизволите, сударь, иль сударыня?""",
                                                                                        reply_markup=kb_main.main_main)

    if orm.insert_user(message.from_user.id):
        None
    else:
        user = Users(telegram_id=message.from_user.id, username=f"@{message.from_user.username}")
        with session_factory() as session:
            session.add(user)
            session.commit()
            print("[SUCCESS] Добавлен новый пользователь в БД")

@router.message(Command("switch_to_main"))
async def cmd_switch_to_main(message: Message):
    await message.reply('Вы сменили режим "Шпион" на "Основной"', reply_markup=kb_main.main_main)

@router.message(F.text == "О Евгение Онегине")
async def cmd_about_onegin(message: Message):
    await message.answer(f"""Евгений Онегин представляет собой читательский дневник + ChatGPT.
Предупреждение: данный бот не представляется для публичного использования. Бот создан для использования в личных целях.""")

@router.message(F.text == "Профиль")
async def cmd_profile(message: Message):
    await message.answer(f"""Ваш профиль, @{message.from_user.username}:

ID: {message.from_user.id}
Прочитано книг: {orm.get_number_all_books(message.from_user.id)}
Запросов в GPT: {orm.get_question_user_to_gpt(message.from_user.id)}""", 
    reply_markup=kb_main.profile)
    
@router.callback_query(F.data == "all_books")
async def cmd_all_books(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(f"""Список ваших книг:
{orm.get_list_user_books(callback.from_user.id)}""", reply_markup=kb_main.add_book)

@router.callback_query(F.data == "add_book")
async def cmd_add_book(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(AddedBook.waiting_for_name)
    await callback.message.edit_text("Введите название книги:", reply_markup=kb_main.back)

@router.callback_query(F.data == "delete_book")
async def cmd_delete_book(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text("Выберите книгу, которую хотите удалить:", 
                                     reply_markup=kb_main.delete_books(callback.from_user.id))
    
@router.callback_query(F.data.startswith("book_"))
async def cmd_delete_book_success(callback: CallbackQuery):
    callback.answer()
    book_id = int(callback.data.split("_")[-1])
    with session_factory() as session:
        delete_success = orm.delete_book(callback.from_user.id, book_id)
        if delete_success:
            await callback.message.edit_text("Книга успешно удалена.", reply_markup=kb_main.back)
        else:
            await callback.message.answer("Произошла ошибка при удалении книги.")

@router.message(AddedBook.waiting_for_name)
async def cmd_process_book_name(message: Message, state: FSMContext):
    book_name = message.text
    await state.update_data(book_name=book_name)
    await state.set_state(AddedBook.waiting_for_author)
    await message.answer("Введите автора книги:", reply_markup=kb_main.back)

@router.message(AddedBook.waiting_for_author)
async def cmd_process_author_book(message: Message, state: FSMContext):
    author_book = message.text
    data = await state.get_data()
    book_name = data.get('book_name')
    orm.add_books_for_user(message.from_user.id, book_name, author_book)
    await state.clear()
    await message.answer("✅ Книга успешно добавлена!")

@router.callback_query(F.data == "back")
async def cmd_back(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(f"""Ваш профиль, @{callback.from_user.username}:

ID: {callback.from_user.id}
Прочитано книг: {orm.get_number_all_books(callback.from_user.id)}
Запросов в GPT: {orm.get_question_user_to_gpt(callback.from_user.id)}""", reply_markup=kb_main.profile)
    
@router.message(F.text == "Онегин GPT")
async def cmd_onegin_gpt(message: Message, state: FSMContext):
    await state.set_state(Generate.generate_wait)
    await message.answer("""Вы вошли в режим Онегин GPT. Для выхода из режима, нажмите кнопку "Выйти из режима" """, reply_markup=kb_main.cancel)

@router.message(Generate.generate_wait)
async def cmd_generate_response(message: Message, state: FSMContext):
    with session_factory() as session:
        msg = await message.answer("📝Онегин пишет письмо...") 
        await state.update_data(text_user=message.text)
        data = await state.get_data()
        response = await onegin_generate(text=data['text_user'])
        plus_request_to_gpt = session.query(Users).filter(Users.telegram_id == message.from_user.id).first()
        if plus_request_to_gpt:
            plus_request_to_gpt.requests_in_gpt += 1
            session.commit()
        else:
            None
        await msg.delete()
        await message.reply(f"""✉️Письмо Онегина к {message.from_user.first_name}\n
    {response}""", reply_markup=kb_main.cancel)

@router.callback_query(F.data == 'cancel', Generate.generate_wait)
async def cancel_order(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.answer()
    await callback.message.answer("Вы вышли из режима.")