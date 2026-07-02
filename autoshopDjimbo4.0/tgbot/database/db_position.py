# - *- coding: utf- 8 - *-
from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage
from tgbot.utils.const_functions import ded, get_unix


# Модель таблицы
class PositionModel(BaseModel):
    increment: int
    category_id: int
    position_id: int
    position_name: str
    position_price: float
    position_desc: str
    position_photo: str
    position_unix: int


# Работа с позициями
class Positionx(BaseStorage):
    storage_name = "storage_position"
    model = PositionModel
    pk_field = "position_id"

    # Добавление записи
    @classmethod
    def add(
            cls,
            category_id: int,
            position_id: int,
            position_name: str,
            position_price: float,
            position_desc: str,
            position_photo: str,
    ):
        position_unix = get_unix()

        with cls._connect() as con:
            con.execute(
                ded(f"""
                    INSERT INTO {cls.storage_name} (
                        position_id,
                        position_name,
                        position_price,
                        position_desc,
                        position_photo,
                        position_unix,
                        category_id
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """),
                [
                    position_id,
                    position_name,
                    position_price,
                    position_desc,
                    position_photo,
                    position_unix,
                    category_id,
                ],
            )
