# - *- coding: utf- 8 - *-
from typing import Union

from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage
from tgbot.utils.const_functions import ded, get_unix


# Модель таблицы
class PurchasesModel(BaseModel):
    increment: int
    user_id: int
    user_balance_before: float
    user_balance_after: float
    purchase_receipt: Union[str, int]
    purchase_data: str
    purchase_count: int
    purchase_price: float
    purchase_price_one: float
    purchase_position_id: int
    purchase_position_name: str
    purchase_category_id: int
    purchase_category_name: str
    purchase_unix: int


# Работа с покупками
class Purchasesx(BaseStorage):
    storage_name = "storage_purchases"
    model = PurchasesModel
    pk_field = "purchase_receipt"

    # Добавление записи
    @classmethod
    def add(
            cls,
            user_id: int,
            user_balance_before: float,
            user_balance_after: float,
            purchase_receipt: Union[str, int],
            purchase_data: str,
            purchase_count: int,
            purchase_price: float,
            purchase_price_one: float,
            purchase_position_id: int,
            purchase_position_name: str,
            purchase_category_id: int,
            purchase_category_name: str,
    ):
        purchase_unix = get_unix()

        with cls._connect() as con:
            con.execute(
                ded(f"""
                    INSERT INTO {cls.storage_name} (
                        user_id,
                        user_balance_before,
                        user_balance_after,
                        purchase_receipt,
                        purchase_data,
                        purchase_count,
                        purchase_price,
                        purchase_price_one,
                        purchase_position_id,
                        purchase_position_name,
                        purchase_category_id,
                        purchase_category_name,
                        purchase_unix
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """),
                [
                    user_id,
                    user_balance_before,
                    user_balance_after,
                    purchase_receipt,
                    purchase_data,
                    purchase_count,
                    purchase_price,
                    purchase_price_one,
                    purchase_position_id,
                    purchase_position_name,
                    purchase_category_id,
                    purchase_category_name,
                    purchase_unix,
                ],
            )
