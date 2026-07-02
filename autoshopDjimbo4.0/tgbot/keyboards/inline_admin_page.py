# - *- coding: utf- 8 - *-
from aiogram.types import InlineKeyboardMarkup

from tgbot.database.db_category import Categoryx
from tgbot.database.db_item import Itemx
from tgbot.database.db_position import Positionx
from tgbot.keyboards.keyboard_utils import build_paginated_keyboard


# fp - flip page

################################################################################
############################## ИЗМЕНЕНИЕ КАТЕГОРИИ #############################
# Cтраницы выбора категории для изменения
def category_edit_swipe_fp(remover) -> InlineKeyboardMarkup:
    get_categories = Categoryx.get_all()

    return build_paginated_keyboard(
        items=get_categories,
        remover=remover,
        item_label=lambda c: c.category_name,
        item_data=lambda c, r: f"category_edit_open:{c.category_id}:{r}",
        swipe_prefix="catategory_edit_swipe",
    )


################################################################################
################################ СОЗДАНИЕ ПОЗИЦИИ ##############################
# Страницы выбора категории для позиции
def position_add_swipe_fp(remover) -> InlineKeyboardMarkup:
    get_categories = Categoryx.get_all()

    return build_paginated_keyboard(
        items=get_categories,
        remover=remover,
        item_label=lambda c: c.category_name,
        item_data=lambda c, r: f"position_add_open:{c.category_id}",
        swipe_prefix="position_add_swipe",
    )


################################################################################
############################### ИЗМЕНЕНИЕ ПОЗИЦИИ ##############################
# Cтраницы категорий для изменения позиции
def position_edit_category_swipe_fp(remover) -> InlineKeyboardMarkup:
    get_categories = Categoryx.get_all()

    return build_paginated_keyboard(
        items=get_categories,
        remover=remover,
        item_label=lambda c: c.category_name,
        item_data=lambda c, r: f"position_edit_category_open:{c.category_id}",
        swipe_prefix="position_edit_category_swipe",
    )


# Cтраницы выбора позиции для изменения
def position_edit_swipe_fp(remover, category_id) -> InlineKeyboardMarkup:
    get_positions = Positionx.gets(category_id=category_id)

    def position_label(p):
        get_items = Itemx.gets(position_id=p.position_id)
        return f"{p.position_name} | {p.position_price}₽ | {len(get_items)} шт"

    return build_paginated_keyboard(
        items=get_positions,
        remover=remover,
        item_label=position_label,
        item_data=lambda p, r: f"position_edit_open:{p.position_id}:{category_id}:{r}",
        swipe_prefix=f"position_edit_swipe:{category_id}",
        back_data="position_edit_category_swipe:0",
    )


################################################################################
############################### ДОБАВЛЕНИЕ ТОВАРОВ #############################
# Страницы категорий для добавления товаров
def item_add_category_swipe_fp(remover) -> InlineKeyboardMarkup:
    get_categories = Categoryx.get_all()

    return build_paginated_keyboard(
        items=get_categories,
        remover=remover,
        item_label=lambda c: c.category_name,
        item_data=lambda c, r: f"item_add_category_open:{c.category_id}:{r}",
        swipe_prefix="item_add_category_swipe",
    )


# Страницы позиций для добавления товаров
def item_add_position_swipe_fp(remover, category_id) -> InlineKeyboardMarkup:
    get_positions = Positionx.gets(category_id=category_id)

    def position_label(p):
        get_items = Itemx.gets(position_id=p.position_id)
        return f"{p.position_name} | {p.position_price}₽ | {len(get_items)} шт"

    return build_paginated_keyboard(
        items=get_positions,
        remover=remover,
        item_label=position_label,
        item_data=lambda p, r: f"item_add_position_open:{p.position_id}:{category_id}",
        swipe_prefix=f"item_add_position_swipe:{category_id}",
        back_data="products_add_category_swipe:0",
    )


################################################################################
################################ УДАЛЕНИЕ ТОВАРОВ ##############################
# Страницы товаров для удаления
def item_delete_swipe_fp(remover, position_id, category_id) -> InlineKeyboardMarkup:
    get_items = Itemx.gets(position_id=position_id)

    return build_paginated_keyboard(
        items=get_items,
        remover=remover,
        item_label=lambda i: i.item_data,
        item_data=lambda i, r: f"item_delete_open:{i.item_id}",
        swipe_prefix=f"item_delete_swipe:{position_id}:{category_id}",
        back_data=f"position_edit_open:{position_id}:{category_id}:0",
    )
