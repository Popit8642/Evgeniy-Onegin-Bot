from datetime import datetime
from sqlalchemy import BigInteger, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column()
    all_reads_books: Mapped[int] = mapped_column(default=0)
    requests_in_gpt: Mapped[int] = mapped_column(default=0)
    registered_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    active_broadcast: Mapped[bool] = mapped_column(default=True, nullable=True)
    admin: Mapped[bool] = mapped_column(default=False)

    list_books: Mapped[list["Users_Books"]] = relationship(back_populates="user", cascade="all, delete-orphan")

class Users_Books(Base):
    __tablename__ = 'users_books'

    id: Mapped[int] = mapped_column(primary_key=True)
    name_book: Mapped[str] = mapped_column(String(100))
    author_book: Mapped[str] = mapped_column(String(75))
    data_added: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped["Users"] = relationship(back_populates="list_books")
    user_fk: Mapped[int] = mapped_column(ForeignKey("users.id"))

class Broadcast(Base):
    __tablename__ = "broadcasts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    message: Mapped[str] = mapped_column(nullable=False)
    sent_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)