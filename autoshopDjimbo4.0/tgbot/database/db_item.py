# - *- coding: utf- 8 - *-
import math

from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage, update_format_where
from tgbot.utils.const_functions import ded, clear_list, gen_id, get_unix, clear_html


# Модель таблицы
class ItemModel(BaseModel):
    user_id: int
    category_id: int
    position_id: int
    item_id: int
    item_unix: int
    item_data: str


# Работа с товарами
class Itemx(BaseStorage):
    storage_name = "storage_item"
    model = ItemModel
    pk_field = "item_id"

    # Добавление записей
    @classmethod
    def add(
            cls,
            user_id: int,
            category_id: int,
            position_id: int,
            item_datas: list[str],
    ):
        item_unix = get_unix()

        with cls._connect() as con:
            item_datas = clear_list(item_datas)

            for item_data in item_datas:
                item_id = gen_id()
                item_data = clear_html(item_data.strip())

                con.execute(
                    ded(f"""
                        INSERT INTO {cls.storage_name} (
                            user_id,
                            category_id,
                            position_id,
                            item_id,
                            item_unix,
                            item_data
                        ) VALUES (?, ?, ?, ?, ?, ?)
                    """),
                    [
                        user_id,
                        category_id,
                        position_id,
                        item_id,
                        item_unix,
                        item_data,
                    ],
                )

    # Покупка товара
    @classmethod
    def buy(cls, get_items: list[ItemModel], count: int) -> tuple[list[str], int]:
        with cls._connect() as con:
            save_items, save_len = [], 0

            for x, select_item in enumerate(get_items):
                if x != count:
                    if count > 1:
                        select_data = f"{x + 1}. {select_item.item_data}"
                    else:
                        select_data = select_item.item_data

                    save_items.append(select_data)
                    sql, parameters = update_format_where(
                        f"DELETE FROM {cls.storage_name}",
                        {"item_id": select_item.item_id},
                    )
                    con.execute(sql, parameters)

                    if len(select_data) >= save_len:
                        save_len = len(select_data)
                else:
                    break

            save_len = math.ceil(3500 / (save_len + 1))

        return save_items, save_len
