# models.py
from dataclasses import dataclass

@dataclass
class Client:
    """
    Класс для хранения информации о клиенте.

    """
    Имя: str
    Телефон: str
    Элпочта: str
    Адрес: str

@dataclass
class Product:
    """
    Класс для хранения информации о товаре.

    """
    Название: str
    Цена: float

@dataclass
class Order:
    """
    Класс для хранения информации о заказе.

    """
    Номер_заказа: int
    Клиент: str
    Товар: str
    Количество: int
    Стоимость: float