# - *- coding: utf- 8 - *-
from pydantic import BaseModel

from tgbot.database.db_helper import BaseStorage


# Модель таблицы
class PaymentModel(BaseModel):
    qiwi_login: str
    qiwi_token: str
    yoomoney_token: str
    way_qiwi: str
    way_yoomoney: str


# Работа с платежными системами
class Paymentsx(BaseStorage):
    storage_name = "storage_payment"
    model = PaymentModel
