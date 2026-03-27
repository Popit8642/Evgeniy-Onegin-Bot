import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from app.handlers_spy import router as router_spy
from app.handlers_main import router as router_main
from app.admin import router as router_admin

bot = Bot(token="")


async def main():
    session = AiohttpSession(proxy="")
    bot = Bot(token="", session=session)
    dp = Dispatcher()
    dp.include_router(router_spy)
    dp.include_router(router_main)
    dp.include_router(router_admin)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        print("[SUCCESS] Бот успешно включен")
        asyncio.run(main())
    except Exception as e:
        print(f"[INFO] Бот отключен: {e}")