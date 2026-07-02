# - *- coding: utf- 8 - *-
from typing import Union

from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage
from tgbot.utils.const_functions import get_unix, ded


# Модель таблицы
class RefillModel(BaseModel):
    increment: int
    user_id: int
    refill_comment: str
    refill_amount: float
    refill_receipt: Union[str, int]
    refill_method: str
    refill_unix: int


# Работа с пополнениями
class Refillx(BaseStorage):
    storage_name = "storage_refill"
    model = RefillModel
    pk_field = "refill_receipt"

    # Добавление записи
    @classmethod
    def add(
            cls,
            user_id: int,
            refill_comment: str,
            refill_amount: float,
            refill_receipt: Union[str, int],
            refill_method: str,
    ):
        refill_unix = get_unix()

        with cls._connect() as con:
            con.execute(
                ded(f"""
                    INSERT INTO {cls.storage_name} (
                        user_id,
                        refill_comment,
                        refill_amount,
                        refill_receipt,
                        refill_method,
                        refill_unix
                    ) VALUES (?, ?, ?, ?, ?, ?)
                """),
                [
                    user_id,
                    refill_comment,
                    refill_amount,
                    refill_receipt,
                    refill_method,
                    refill_unix,
                ],
            )
