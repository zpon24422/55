# - *- coding: utf- 8 - *-
import math

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from tgbot.utils.const_functions import ikb


# Построение клавиатуры с пагинацией
def build_paginated_keyboard(
    items: list,
    remover: int,
    item_label,
    item_data,
    swipe_prefix: str,
    back_data: str = None,
    page_size: int = 10,
) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    total = len(items)
    if (page_size - (total % page_size)) != page_size:
        remover_page = total + (page_size - (total % page_size))
    else:
        remover_page = total

    if remover >= total:
        remover -= page_size

    for count, idx in enumerate(range(remover, total)):
        if count < page_size:
            keyboard.row(
                ikb(item_label(items[idx]), data=item_data(items[idx], remover))
            )

    total_pages = math.ceil(total / page_size)

    if total <= page_size:
        ...
    elif total > page_size and remover < page_size:
        if total > page_size * 2:
            keyboard.row(
                ikb(f"1/{total_pages}", data="..."),
                ikb("➡️", data=f"{swipe_prefix}:{remover + page_size}"),
                ikb("⏩", data=f"{swipe_prefix}:{remover_page}"),
            )
        else:
            keyboard.row(
                ikb(f"1/{total_pages}", data="..."),
                ikb("➡️", data=f"{swipe_prefix}:{remover + page_size}"),
            )
    elif remover + page_size >= total:
        current_page = str(remover + page_size)[:-1]
        if total > page_size * 2:
            keyboard.row(
                ikb("⏪", data=f"{swipe_prefix}:0"),
                ikb("⬅️", data=f"{swipe_prefix}:{remover - page_size}"),
                ikb(f"{current_page}/{total_pages}", data="..."),
            )
        else:
            keyboard.row(
                ikb("⬅️", data=f"{swipe_prefix}:{remover - page_size}"),
                ikb(f"{current_page}/{total_pages}", data="..."),
            )
    else:
        current_page = str(remover + page_size)[:-1]
        if total > page_size * 2:
            if remover >= page_size * 2:
                keyboard.row(
                    ikb("⏪", data=f"{swipe_prefix}:0"),
                    ikb("⬅️", data=f"{swipe_prefix}:{remover - page_size}"),
                    ikb(f"{current_page}/{total_pages}", data="..."),
                    ikb("➡️", data=f"{swipe_prefix}:{remover + page_size}"),
                )
            else:
                keyboard.row(
                    ikb("⬅️", data=f"{swipe_prefix}:{remover - page_size}"),
                    ikb(f"{current_page}/{total_pages}", data="..."),
                    ikb("➡️", data=f"{swipe_prefix}:{remover + page_size}"),
                )

            if remover_page - page_size * 2 > remover:
                keyboard.add(
                    ikb("⏩", data=f"{swipe_prefix}:{remover_page}"),
                )
        else:
            keyboard.row(
                ikb("⬅️", data=f"{swipe_prefix}:{remover - page_size}"),
                ikb(f"{current_page}/{total_pages}", data="..."),
                ikb("➡️", data=f"{swipe_prefix}:{remover + page_size}"),
            )

    if back_data is not None:
        keyboard.row(ikb("🔙 Вернуться", data=back_data))

    return keyboard.as_markup()


# Клавиатура подтверждения/отмены
def confirm_cancel_finl(
    confirm_data: str,
    cancel_data: str,
    confirm_text: str = "✅ Да, удалить все",
    cancel_text: str = "❌ Нет, отменить",
) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(
        ikb(confirm_text, data=confirm_data),
        ikb(cancel_text, data=cancel_data),
    )

    return keyboard.as_markup()


# Клавиатура с одной кнопкой
def single_button_finl(text: str, data: str) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()

    keyboard.row(ikb(text, data=data))

    return keyboard.as_markup()
