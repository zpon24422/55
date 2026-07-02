# - *- coding: utf- 8 - *-
from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage
from tgbot.utils.const_functions import get_unix, ded


# Модель таблицы
class UserModel(BaseModel):
    increment: int
    user_id: int
    user_login: str
    user_name: str
    user_balance: float
    user_refill: float
    user_give: float
    user_unix: int


# Работа с юзером
class Userx(BaseStorage):
    storage_name = "storage_users"
    model = UserModel
    pk_field = "user_id"

    # Добавление записи
    @classmethod
    def add(
            cls,
            user_id: int,
            user_login: str,
            user_name: str,
    ):
        user_balance = 0
        user_refill = 0
        user_give = 0
        user_unix = get_unix()

        with cls._connect() as con:
            con.execute(
                ded(f"""
                    INSERT INTO {cls.storage_name} (
                        user_id,
                        user_login,
                        user_name,
                        user_balance,
                        user_refill,
                        user_give,
                        user_unix
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """),
                [
                    user_id,
                    user_login,
                    user_name,
                    user_balance,
                    user_refill,
                    user_give,
                    user_unix,
                ],
            )
