from aiogram import Router
from .user_start import router as user_start_router

users = Router()
users.include_router(user_start_router)
