import asyncio
from loader import bot, dp, start_log_forwarder


from utils.notify_admins import on_startup_notify
from handlers.users import users as users_router


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await start_log_forwarder()

    dp.include_router(users_router)


    await on_startup_notify(bot)
    await dp.start_polling(bot, skip_updates=True)


if __name__ == "__main__":
    asyncio.run(main())


