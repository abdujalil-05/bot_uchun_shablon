from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from data.config.config import BOT_TOKEN
import os
import asyncio
import builtins

# Botni yaratishda default xossalarini beramiz
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode="HTML")
)

dp = Dispatcher()

# 🔔 Konsol printlarini Telegram guruhiga forward qilish (butun loyiha bo‘yicha)
LOG_CHAT_ID = int(os.getenv("LOG_CHAT_ID", "-1003279961524"))
_orig_print = builtins.print
_log_queue: asyncio.Queue | None = None
_log_worker_started = False
_log_backlog = []


async def _log_worker():
    global _log_queue
    if _log_queue is None:
        _log_queue = asyncio.Queue()
    while True:
        text = await _log_queue.get()
        try:
            await bot.send_message(chat_id=LOG_CHAT_ID, text=text[:4000])
        except Exception:
            pass
        _log_queue.task_done()


async def start_log_forwarder():
    """
    Log workerni ishga tushiradi, backlogni navbatga qo'yadi.
    """
    global _log_worker_started, _log_queue
    if _log_worker_started or not LOG_CHAT_ID:
        return
    _log_worker_started = True
    if _log_queue is None:
        _log_queue = asyncio.Queue()
    for item in _log_backlog:
        _log_queue.put_nowait(item)
    _log_backlog.clear()
    asyncio.create_task(_log_worker())


def _notify_print(*args, **kwargs):
    # Avval konsolga chiqaramiz
    _orig_print(*args, **kwargs)

    if not LOG_CHAT_ID:
        return

    try:
        text = " ".join(str(a) for a in args).strip()
        if not text:
            return
    except Exception:
        return

    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        # loop hali yo'q — backlogga saqlaymiz
        _log_backlog.append(text)
        return

    # Worker ishga tushmagan bo'lsa, ishga tushiramiz
    if not _log_worker_started:
        try:
            loop.create_task(start_log_forwarder())
        except Exception:
            pass

    # navbatga qo'shamiz
    try:
        if _log_queue is None:
            # ehtiyot chorasi
            return
        _log_queue.put_nowait(text)
    except Exception:
        pass


builtins.print = _notify_print
