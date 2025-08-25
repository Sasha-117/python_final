# db.py
import os
import pandas as pd
from models import Client, Product, Order
import pathlib

script_dir = pathlib.Path(__file__).parent

clients_file = script_dir / 'client.csv'
products_file = script_dir / 'product.csv'
orders_file = script_dir / 'order.csv'

def load_clients():
    """
    Загружаем данные о клиентах из client.csv или создаем пустой файл
    
    """
    if clients_file.exists():
        return pd.read_csv(clients_file)
    return pd.DataFrame(columns=["Имя", "Телефон", "Эл.почта", "Адрес"])

def save_clients(df):
    """
    Сохраняем веденные данные в CSV файл.
    
    """
    df.to_csv(clients_file, index=False)

def load_products():
    """
    Загружаем данные о продуктах из product.csv или создаем пустой файл
    
    """
    if os.path.exists(products_file):
        return pd.read_csv(products_file)
    return pd.DataFrame(columns=["Название", "Цена"])

def save_products(df):
    """
    Сохраняем веденные данные в CSV файл.

    """
    df.to_csv(products_file, index=False)

def load_orders():
    """
    Загружаем данные о заказах из order.csv или создаем пустой файл
    
    """
    if os.path.exists(orders_file):
        return pd.read_csv(orders_file)
    return pd.DataFrame(columns=["Номер заказа", "Клиент", "Товар", "Количество", "Стоимость"])

def save_orders(df):
    """
    Сохраняем веденные данные в CSV файл.
    
    """
    df.to_csv(orders_file, index=False)