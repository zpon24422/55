# - *- coding: utf- 8 - *-
import math

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from tgbot.database.db_category import Categoryx
from tgbot.database.db_item import Itemx
from tgbot.keyboards.keyboard_utils import build_paginated_keyboard
from tgbot.utils.const_functions import ikb
from tgbot.utils.misc_functions import get_positions_items


# fp - flip page


################################################################################
################################ ПОКУПКИ ТОВАРОВ ###############################
# Страницы категорий при покупке товара
def prod_item_category_swipe_fp(remover) -> InlineKeyboardMarkup:
    get_categories = Categoryx.get_all()

    return build_paginated_keyboard(
        items=get_categories,
        remover=remover,
        item_label=lambda c: c.category_name,
        item_data=lambda c, r: f"buy_category_open:{c.category_id}:0",
        swipe_prefix="buy_category_swipe",
    )


# Страницы позиций для покупки товаров
def prod_item_position_swipe_fp(remover, category_id) -> InlineKeyboardMarkup:
    get_positions = get_positions_items(category_id)

    def position_label(p):
        get_items = Itemx.gets(position_id=p.position_id)
        return f"{p.position_name} | {p.position_price}₽ | {len(get_items)} шт"

    return build_paginated_keyboard(
        items=get_positions,
        remover=remover,
        item_label=position_label,
        item_data=lambda p, r: f"buy_position_open:{p.position_id}:{r}",
        swipe_prefix=f"buy_position_swipe:{category_id}",
        back_data="buy_category_swipe:0",
    )


################################################################################
################################ НАЛИЧИЕ ТОВАРОВ ###############################
# Страницы наличия товаров
def prod_available_swipe_fp(remover_now: int, remover_max: int) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    if remover_max > 1:
        if remover_now > 1 and remover_max >= 3:
            keyboard.add(
                ikb("⏪", data=f"user_available_swipe:{0}"),
            )

        if remover_now >= 1:
            keyboard.add(
                ikb("⬅️", data=f"user_available_swipe:{remover_now - 1}"),
            )

        keyboard.add(
            ikb(f"{remover_now + 1}/{remover_max}", data="...")
        )

        if remover_now + 1 < remover_max:
            keyboard.add(
                ikb("➡️", data=f"user_available_swipe:{remover_now + 1}"),
            )

        if remover_now + 1 < remover_max - 1 and remover_max >= 3:
            keyboard.add(
                ikb("⏩", data=f"user_available_swipe:{remover_max - 1}"),
            )

        keyboard.adjust(5)

    return keyboard.as_markup()
