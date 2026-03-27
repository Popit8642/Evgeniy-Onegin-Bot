from sqlalchemy import select
from .database_main import session_factory
from .models import Users, Users_Books


def insert_user(tg_id: int) -> bool:
    with session_factory() as session:
        user = session.query(Users).filter(Users.telegram_id == tg_id).first()
        return user is not None
    
def get_number_all_books(tg_id):
    with session_factory() as session:
        books_to_user = session.query(Users).filter(Users.telegram_id == tg_id).first()
        return books_to_user.all_reads_books
    
def get_question_user_to_gpt(tg_id):
    with session_factory() as session:
        gpt_to_user = session.query(Users).filter(Users.telegram_id == tg_id).first()
        return gpt_to_user.requests_in_gpt
    
def add_books_for_user(tg_id, name_book, author_book):
    with session_factory() as session:
        user = session.query(Users).filter_by(telegram_id=tg_id).first()
        new_book = Users_Books(name_book=name_book, author_book=author_book)
        user.list_books.append(new_book)
        user.all_reads_books += 1
        session.commit()

def get_list_user_books(tg_id):
    with session_factory() as session:
        books_for_user = session.query(Users).filter_by(telegram_id=tg_id).first()
        all_list_books = books_for_user.list_books

        if not all_list_books:
            return "Список пуст"
        
        response = ""
        for book in all_list_books:
            response += f"""————————————————————————
Название книги: {book.name_book}
Автор: {book.author_book}
————————————————————————\n"""
        return response
    
def get_l_u_b_f_d(tg_id):
    with session_factory() as session:
        books_for_user = session.query(Users).filter_by(telegram_id=tg_id).first()
        return books_for_user.list_books
    
def delete_book(tg_id, book_id):
    with session_factory() as session:
        user = session.query(Users).filter_by(telegram_id=tg_id).first()
        None if not user else user
        
        book = session.query(Users_Books).filter_by(id=book_id, user_fk=user.id).first()
        None if not book else book

        session.delete(book)
        user.all_reads_books -= 1
        session.commit()
        return True
    
def is_admin(telegram_id: int) -> bool:
    with session_factory() as session:
        user = session.query(Users).filter(Users.telegram_id == telegram_id).first()
        return user is not None and user.admin
