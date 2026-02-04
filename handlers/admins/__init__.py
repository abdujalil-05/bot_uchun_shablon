from aiogram import Router
from .admin_menu_handler import router as admin_menu_handler_router

admins = Router()
admins.include_router(admin_menu_handler_router)
