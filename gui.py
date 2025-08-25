# gui.py
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import db
import analysis
import re

class AppGUI(tk.Tk):
    """
    Создаем основное окно приложения с вкладками для работы с клиентами, товарами и заказами.
    
    """
    def __init__(self):
        """
        Создаем интерфейс, затем загружаем данные и настраиваем вкладки.
        """
        super().__init__()
        self.title("Менеджер данных")
        self.geometry("900x700")
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        # Загружаем данные
        self.df_clients = db.load_clients()
        self.df_products = db.load_products()
        self.df_orders = db.load_orders()

        # Определяем счетчик заказа
        self.order_counter = self.df_orders["Номер заказа"].max() + 1 if not self.df_orders.empty else 1

        # Создаем вкладки
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.create_clients_tab()
        self.create_products_tab()
        self.create_orders_tab()

    def create_clients_tab(self):
        """
        Создает вкладку для работы с клиентами.
        
        """
        self.frame_clients = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_clients, text='Клиенты')

        # Форма добавления клиента
        self._create_client_form(self.frame_clients)

        # Таблица клиентов
        self._create_clients_table(self.frame_clients)

        # Загрузка данных
        self.load_clients_table()

    def _create_client_form(self, parent):
        """
        Создаем форму для добавления клиента.

        """
        form_frame = tk.Frame(parent)
        form_frame.pack(pady=10, fill=tk.X, padx=5)

        self.client_entries = {}
        for i, label in enumerate(["Имя", "Телефон", "Эл.почта", "Адрес"]):
            tk.Label(form_frame, text=label).grid(row=0, column=i, padx=5)
            entry = tk.Entry(form_frame)
            entry.grid(row=1, column=i, padx=5)
            self.client_entries[label] = entry

        btn_frame = tk.Frame(parent)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить клиента", command=self.add_client).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Удалить клиента", command=self.delete_client).pack(side=tk.LEFT, padx=10)

    def _create_clients_table(self, parent):
        """
        Создаем таблицу для отображения клиентов.

        """
        self.tree_clients = ttk.Treeview(parent, columns=["Имя", "Телефон", "Эл.почта", "Адрес"], show='headings')
        for col in ["Имя", "Телефон", "Эл.почта", "Адрес"]:
            self.tree_clients.heading(col, text=col)
            self.tree_clients.column(col, width=150)
        self.tree_clients.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_clients_table(self):
        """
        Загружаем данные из self.df_clients в таблицу.
        
        """
        self.tree_clients.delete(*self.tree_clients.get_children())
        for _, row in self.df_clients.iterrows():
            self.tree_clients.insert('', tk.END, values=list(row))

    def create_products_tab(self):
        """
        Создаем вкладку для работы с товарами.
        
        """
        self.frame_products = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_products, text='Товары')
        # Форма
        self._create_product_form(self.frame_products)
        # Таблица
        self._create_products_table(self.frame_products)
        self.load_products_table()

    def _create_product_form(self, parent):
        """
        Создаем форму для добавления товара.
        
        """
        form_frame = tk.Frame(parent)
        form_frame.pack(pady=10, fill=tk.X, padx=5)

        self.product_entries = {}
        for i, label in enumerate(["Название", "Цена"]):
            tk.Label(form_frame, text=label).grid(row=0, column=i, padx=5)
            entry = tk.Entry(form_frame)
            entry.grid(row=1, column=i, padx=5)
            self.product_entries[label] = entry

        btn_frame = tk.Frame(parent)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить товар", command=self.add_product).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Удалить товар", command=self.delete_product).pack(side=tk.LEFT, padx=10)

    def _create_products_table(self, parent):
        """
        Создаем таблицу для отображения товаров.
        
        """
        self.tree_products = ttk.Treeview(parent, columns=["Название", "Цена"], show='headings')
        for col in ["Название", "Цена"]:
            self.tree_products.heading(col, text=col)
            self.tree_products.column(col, width=150)
        self.tree_products.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_products_table(self):
        """
        Загружаем данные из self.df_products в таблицу.
        
        """
        self.tree_products.delete(*self.tree_products.get_children())
        for _, row in self.df_products.iterrows():
            self.tree_products.insert('', tk.END, values=list(row))

    def create_orders_tab(self):
        """
        Создаем вкладку для работы с заказами.
        
        """
        self.frame_orders = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_orders, text='Заказы')
        # Форма заказа
        self._create_order_form(self.frame_orders)
        # Таблица заказов
        self._create_orders_table(self.frame_orders)
        self.load_orders_table()
        
        btn_analysis = tk.Button(self.frame_orders, text="Показать граф связей клиентов", command=self.show_clients_graph)
        btn_analysis.pack(pady=5)

    def _create_order_form(self, parent):
        """
        Создаем форму для добавления заказа.
        
        """
        form_frame = tk.Frame(parent)
        form_frame.pack(pady=10, fill=tk.X, padx=5)

        self.order_number_lbl = tk.Label(form_frame, text=f"Номер заказа: {self.order_counter}")
        self.order_number_lbl.grid(row=0, column=0, padx=5, pady=5)

        # Выбор клиента
        tk.Label(form_frame, text="Клиент").grid(row=1, column=0, padx=5, pady=2)
        self.client_var = tk.StringVar()
        self.client_combobox = ttk.Combobox(form_frame, textvariable=self.client_var, state='readonly')
        self.client_combobox.grid(row=2, column=0, padx=5)

        # Выбор товара
        tk.Label(form_frame, text="Товар").grid(row=1, column=1, padx=5, pady=2)
        self.product_var = tk.StringVar()
        self.product_combobox = ttk.Combobox(form_frame, textvariable=self.product_var, state='readonly')
        self.product_combobox.grid(row=2, column=1, padx=5)

        # Количество
        tk.Label(form_frame, text="Кол-во").grid(row=1, column=2, padx=5, pady=2)
        self.qty_entry = tk.Entry(form_frame, width=10)
        self.qty_entry.grid(row=2, column=2, padx=5)

        # Обновляем списки
        self.update_client_product_lists()

        # Кнопки
        btn_frame = tk.Frame(parent)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Добавить заказ", command=self.add_order).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Удалить заказ", command=self.delete_order).pack(side=tk.LEFT, padx=10)

    def _create_orders_table(self, parent):
        """
        Создаем таблицу для отображения заказов.
        
        """
        self.tree_orders = ttk.Treeview(parent, columns=["Номер заказа", "Клиент", "Товар", "Кол-во", "Стоимость"], show='headings')
        for col in ["Номер заказа", "Клиент", "Товар", "Кол-во", "Стоимость"]:
            self.tree_orders.heading(col, text=col)
            self.tree_orders.column(col, width=100)
        self.tree_orders.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_clients_table(self):
        """
        Загружаем клиентов в таблицу.
        
        """
        self.tree_clients.delete(*self.tree_clients.get_children())
        for _, row in self.df_clients.iterrows():
            self.tree_clients.insert('', tk.END, values=list(row))

    def load_products_table(self):
        """
        Загружаем товары в таблицу.
        
        """
        self.tree_products.delete(*self.tree_products.get_children())
        for _, row in self.df_products.iterrows():
            self.tree_products.insert('', tk.END, values=list(row))

    def load_orders_table(self):
        """
        Загружаем заказы в таблицу.
        
        """
        self.tree_orders.delete(*self.tree_orders.get_children())
        for _, row in self.df_orders.iterrows():
            cost_str = f"{row['Стоимость']:.2f}"
            self.tree_orders.insert('', tk.END, values=[
                row["Номер заказа"], row["Клиент"], row["Товар"], row["Количество"], cost_str
            ])

    def update_client_product_lists(self):
        """
        Обновляем списки выбора клиентов и товаров.
        
        """
        clients = self.df_clients["Имя"].tolist()
        self.client_combobox['values'] = clients
        if clients:
            self.client_combobox.current(0)
        else:
            self.client_combobox.set('')

        products = self.df_products["Название"].tolist()
        self.product_combobox['values'] = products
        if products:
            self.product_combobox.current(0)
        else:
            self.product_combobox.set('')

    def add_client(self):
        """
        Добавляем нового клиента из формы. Делаем проверки на полное заполнение формы, а также соответствие телефона и почты клиента нужным критериям через регекс.
        
        """
        data = {label: self.client_entries[label].get().strip() for label in self.client_entries}
        if not all(data.values()):
            messagebox.showwarning("Предупреждение", "Заполните все поля")
            return
        if not re.fullmatch(r'(^8|7|\+7)\d{10}', self.client_entries["Телефон"].get().strip()):
            messagebox.showerror("Ошибка ввода", "Введён некорректный номер телефона.")
            return
        if not re.fullmatch(r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', self.client_entries["Эл.почта"].get().strip()):
            messagebox.showerror("Ошибка ввода", "Введён некорректный адрес электронной почты.")
            return
        self.df_clients = pd.concat([self.df_clients, pd.DataFrame([data])], ignore_index=True)
        self.load_clients_table()
        self.update_client_product_lists()
        for entry in self.client_entries.values():
            entry.delete(0, tk.END)


    def delete_client(self):
        selected = self.tree_clients.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите клиента для удаления")
            return
        values = self.tree_clients.item(selected[0], 'values')
        # Перед удалением выведите значения
        print("Удаляем клиента:", values)

        # Удаляем по уникальному признаку, например, по имени (если оно уникальное)
        name_to_delete = values[0]
        self.df_clients = self.df_clients[self.df_clients["Имя"] != name_to_delete]
        self.load_clients_table()
        self.update_client_product_lists()

    def add_product(self):
        """
        Добавляем новый товар из формы. Делаем проверки на полное заполнение формы, а также соответствие типа вводимых данных.
        
        """
        name = self.product_entries["Название"].get().strip()
        price = self.product_entries["Цена"].get().strip()
        if not name or not price:
            messagebox.showwarning("Предупреждение", "Заполните все поля")
            return
        try:
            price_value = float(price)
        except:
            messagebox.showwarning("Предупреждение", "Цена должна быть числом")
            return
        self.df_products = pd.concat([self.df_products, pd.DataFrame([{"Название": name, "Цена": price_value}])], ignore_index=True)
        self.load_products_table()
        self.update_client_product_lists()
        for entry in self.product_entries.values():
            entry.delete(0, tk.END)

    def delete_product(self):
        """
        Удаляем выбранный товар.
        
        """
        selected = self.tree_products.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите товар для удаления")
            return
        values = self.tree_products.item(selected[0], 'values')
        mask = (self.df_products["Название"] == values[0]) & (self.df_products["Цена"] == float(values[1]))
        idx = self.df_products[mask].index
        if not idx.empty:
            self.df_products = self.df_products.drop(idx).reset_index(drop=True)
            self.load_products_table()
            self.update_client_product_lists()

    def add_order(self):
        """
        Добавляем новый заказ из формы. Делаем проверки на полное заполнение формы, а также соответствие типа вводимых данных.
        
        """
        client = self.client_var.get()
        product = self.product_var.get()
        qty_str = self.qty_entry.get().strip()

        if not (client and product and qty_str):
            messagebox.showwarning("Предупреждение", "Заполните все поля")
            return

        try:
            qty = int(qty_str)
            if qty <= 0:
                raise ValueError
        except:
            messagebox.showwarning("Предупреждение", "Количество должно быть положительным целым числом")
            return

        # Находим цену товара
        product_row = self.df_products[self.df_products["Название"] == product]
        if product_row.empty:
            messagebox.showwarning("Предупреждение", "Выбранный товар не найден")
            return
        price = float(product_row["Цена"].values[0])
        total = price * qty

        new_order = {
            "Номер заказа": self.order_counter,
            "Клиент": client,
            "Товар": product,
            "Количество": qty,
            "Стоимость": total
        }
        self.df_orders = pd.concat([self.df_orders, pd.DataFrame([new_order])], ignore_index=True)
        self.load_orders_table()

        self.order_counter += 1
        self.order_number_lbl.config(text=f"Номер заказа: {self.order_counter}")
        self.qty_entry.delete(0, tk.END)

    def delete_order(self):
        """
        Удаляем выбранный заказ.
        
        """
        selected = self.tree_orders.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Выберите заказ для удаления")
            return
        values = self.tree_orders.item(selected[0], 'values')
        order_num = int(values[0])
        self.df_orders = self.df_orders[self.df_orders["Номер заказа"] != order_num].reset_index(drop=True)
        self.load_orders_table()
        """
        Работа с графом
        
        """
    def show_clients_graph(self):
        analysis.show_clients_graph(self.df_orders, self.df_clients, self.df_products)

    def on_close(self):
        """
        Сохраняем все данные в файлы перед закрытием.
        
        """
        db.save_clients(self.df_clients)
        db.save_products(self.df_products)
        db.save_orders(self.df_orders)
        self.destroy()