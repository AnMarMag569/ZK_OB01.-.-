class Store:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.items = {}

    # Добавить товар
    def add_item(self, item_name, price):
        self.items[item_name] = price

    # Удалить товар
    def remove_item(self, item_name):
        if item_name in self.items:
            del self.items[item_name]

    # Получить цену
    def get_price(self, item_name):
        if item_name in self.items:
            price = self.items[item_name]
            return f'В магазине "{self.name}" "{item_name}" стоят {price} zł'
        else:
            return f'В магазине "{self.name}" нет товара" "{item_name}"'

    # Обновить цену
    def update_price(self, item_name, new_price):
        if item_name in self.items:
            self.items[item_name] = new_price

    # Вывод ассортимента
    def show_items(self):
        print(f"\nМагазин: {self.name}")
        print(f"Адрес: {self.address}")
        for item, price in self.items.items():
            print(f"{item} - {price} zł")

store1 = Store("Biedronka", "Gdańsk, ul. Długa 1")
store2 = Store("Lidl", "Gdańsk, ul. Kartuska 20")
store3 = Store("Żabka", "Gdańsk, ul. Grunwaldzka 50")

# Biedronka
store1.add_item("яблоки", 2.50)
store1.add_item("бананы", 3.20)
store1.add_item("молоко", 4.00)

# Lidl
store2.add_item("хлеб", 3.00)
store2.add_item("сыр", 8.50)
store2.add_item("йогурт", 2.80)

# Żabka
store3.add_item("кофе", 12.00)
store3.add_item("сэндвич", 9.50)
store3.add_item("вода", 2.00)

print("\n !!! Первоначальный ассортимент товаров в магазинах :")
store1.show_items()
store2.show_items()
store3.show_items()

print("\n\n!!! Цены выбранных товаров :\n")

print(store1.get_price("яблоки"))
print(store2.get_price("молоко"))

print("\n\n !!! Изменилась цена некоторых товаров :\n")

store1.update_price("яблоки", 2.80)
print(store1.get_price("яблоки"))

print("\n\n !!! Закончился товар в магазине :\n")

store3.remove_item("вода")
print(store3.get_price("вода"))

print("\n\n !!! Оставшийся ассортимент товаров в магазинах :")

store1.show_items()
store2.show_items()
store3.show_items()