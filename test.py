import unittest
import pandas as pd
from models import Client, Product, Order

# Предположим, у нас есть функции, которые реализуют логику добавления и удаления в DataFrame.
# Например, если таких функций нет явно, то для примера сделаем опорные функции внутри теста.

def add_client(df, client: Client):
    new_row = pd.DataFrame([client.__dict__])
    return pd.concat([df, new_row], ignore_index=True)

def add_product(df, product: Product):
    new_row = pd.DataFrame([product.__dict__])
    return pd.concat([df, new_row], ignore_index=True)

def add_order(df_orders, order: Order, df_products):
    # ищем цену товара
    product_row = df_products[df_products['Название'] == order.Товар]
    if product_row.empty:
        raise ValueError("Товар не найден")
    price = float(product_row['Цена'].values[0])
    total = price * order.Количество
    new_order = {
        "Номер заказа": order.Номер_заказа,
        "Клиент": order.Клиент,
        "Товар": order.Товар,
        "Количество": order.Количество,
        "Стоимость": total
    }
    new_row = pd.DataFrame([new_order])
    return pd.concat([df_orders, new_row], ignore_index=True)

class TestProjectLogic(unittest.TestCase):

    def test_add_client(self):
        df = pd.DataFrame(columns=["Имя", "Телефон", "Эл.почта", "Адрес"])
        client = Client(Имя="Тест", Телефон="123", Элпочта="test@example.com", Адрес="Москва")
        df_new = add_client(df, client)
        self.assertEqual(len(df_new), 1)
        self.assertEqual(df_new.iloc[0]['Имя'], "Тест")
        print("Добавление клиента - прошло успешно.")

    def test_add_product(self):
        df = pd.DataFrame(columns=["Название", "Цена"])
        product = Product(Название="Товар Тест", Цена=99.9)
        df_new = add_product(df, product)
        self.assertEqual(len(df_new), 1)
        self.assertEqual(df_new.iloc[0]['Название'], "Товар Тест")
        self.assertAlmostEqual(df_new.iloc[0]['Цена'], 99.9)
        print("Добавление товара - прошло успешно.")

    def test_create_order(self):
        df_orders = pd.DataFrame(columns=["Номер заказа", "Клиент", "Товар", "Количество", "Стоимость"])
        df_products = pd.DataFrame([{"Название": "Товар1", "Цена": 10}], columns=["Название", "Цена"])
        order = Order(Номер_заказа=1, Клиент="Тест", Товар="Товар1", Количество=3, Стоимость=0)
        df_orders_new = add_order(df_orders, order, df_products)
        self.assertEqual(len(df_orders_new), 1)
        self.assertEqual(df_orders_new.iloc[0]['Клиент'], "Тест")
        self.assertAlmostEqual(df_orders_new.iloc[0]['Стоимость'], 30.0)
        print("Создание заказа - прошло успешно.")

if __name__ == '__main__':
    unittest.main()