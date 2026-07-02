# - *- coding: utf- 8 - *-
from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage
from tgbot.utils.const_functions import ded, get_unix


# Модель таблицы
class CategoryModel(BaseModel):
    increment: int
    category_id: int
    category_name: str
    category_unix: int


# Работа с категориями
class Categoryx(BaseStorage):
    storage_name = "storage_category"
    model = CategoryModel
    pk_field = "category_id"

    # Добавление записи
    @classmethod
    def add(
            cls,
            category_id: int,
            category_name: str,
    ):
        category_unix = get_unix()

        with cls._connect() as con:
            con.execute(
                ded(f"""
                    INSERT INTO {cls.storage_name} (
                        category_id,
                        category_name,
                        category_unix
                    ) VALUES (?, ?, ?)
                """),
                [
                    category_id,
                    category_name,
                    category_unix,
                ],
            )
