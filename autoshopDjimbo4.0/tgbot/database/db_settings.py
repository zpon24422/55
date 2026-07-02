# - *- coding: utf- 8 - *-
from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage


# Модель таблицы
class SettingsModel(BaseModel):
    status_work: str
    status_refill: str
    status_buy: str
    misc_faq: str
    misc_support: str
    misc_bot: str
    misc_item_hide: str
    misc_profit_day: int
    misc_profit_week: int
    misc_profit_month: int


# Работа с настройками
class Settingsx(BaseStorage):
    storage_name = "storage_settings"
    model = SettingsModel
