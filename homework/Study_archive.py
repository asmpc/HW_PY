from copy import deepcopy


# def create(self, validated_data):
#     return dict(validated_data)
#
# def update(self, instance, validated_data):
#     instance.update(validated_data)
#     return instance


# product = {
#     "name": "Bosch",
#     "price": 100,
#     "quantity": 5,
# }

# Получить цену товара. Если ключ отсутствует, использовать 0.
# Получить количество товара. Если ключ отсутствует, использовать 0.
# Получить процент скидки из ключа discount. Если ключ отсутствует, использовать 0.
# Рассчитать общую стоимость товара с учётом количества и процентной скидки.
# Вывести итоговую стоимость.

# print(product.get("price", 0))
# print(product.get("quantity", 0))
# print(product.get("discount", 0))

# product_1 = {
#     "price": 100,
#     "quantity": 5,
# }
#
# product_2 = {
#     "price": 100,
#     "quantity": 5,
#     "discount": 10,
# }
#
# product_3 = {
#     "price": 100,
# }
#
# from decimal import Decimal
#
# def calculate_product_total(product):
#     price = product.get("price", 0)
#     quantity = product.get("quantity", 0)
#     discount = product.get("discount", 0)
#     return Decimal(price * quantity * (1 - discount/100))
#
# print(calculate_product_total(product_1))
# print(calculate_product_total(product_2))
# print(calculate_product_total(product_3))

# products = [
#     {"brand": "Bosch", "name": "Дрель"},
#     {"brand": "Makita", "name": "Перфоратор"},
#     {"brand": "Bosch", "name": "Шуруповёрт"},
#     {"brand": "Makita", "name": "Пила"},
#     {"brand": "DeWalt", "name": "Шлифмашина"},
# ]
#
# def group_products_by_brand(products):
#     products_group_brand = {}
#     for product in products:
#         products_group_brand.setdefault(product["brand"], []).append(product["name"])
#     return products_group_brand
#
# result_1 = group_products_by_brand(products)
# result_2 = group_products_by_brand(products)
# print(result_1)
# print(result_2)
# print(result_1 == result_2)
# print(result_1 is result_2)

# inventory = {
#     "Дрель": 10,
#     "Перфоратор": 0,
#     "Шуруповёрт": 15,
#     "Пила": 0,
#     "Шлифмашина": 5,
# }
#
# def get_inventory_summary(inventory):
#     total_products = len(inventory)
#     total_quantity = sum(inventory.values())
#     available_products = []
#     unavailable_products = []
#     for key, value in inventory.items():
#         if value > 0:
#             available_products.append(key)
#         else:
#             unavailable_products.append(key)
#
#     return {
#         "total_products": total_products,
#         "total_quantity": total_quantity,
#         "available_products": available_products,
#         "unavailable_products": unavailable_products,
#     }
#
# print(get_inventory_summary(inventory))
#
# # Все товары доступны
# inventory_1 = {
#     "Дрель": 10,
#     "Пила": 5,
# }
#
# # Все товары недоступны
# inventory_2 = {
#     "Дрель": 0,
#     "Пила": 0,
# }
#
# # Пустой склад
# inventory_3 = {}
#
# print(get_inventory_summary({"Дрель": 10, "Пила": 5}))
# print(get_inventory_summary({"Дрель": 0, "Пила": 0}))
# print(get_inventory_summary({}))

# product = {
#     "name": "Дрель",
#     "brand": "Bosch",
#     "price": 100,
#     "stock": 5,
# }
#
# supplier_data = {
#     "price": 120,
#     "stock": 15,
#     "supplier_price": 80,
# }
#
# # Создать поверхностную копию исходного словаря product.
# # Обновить копию данными поставщика.
# # Удалить supplier_price, поскольку закупочную стоимость нельзя показывать клиенту. Если ключ отсутствует, исключение возникать не должно.
# # Добавить ключ discount со значением 0, только если такого ключа ещё нет.
# # Вернуть результирующий словарь.
#
# def prepare_product_data(product, supplier_data):
#     product = product.copy()
#     product.update(supplier_data)
#     product.pop("supplier_price", None)
#     product.setdefault("discount", 0)
#     return product
#
# print(prepare_product_data(product, supplier_data))

# def validate_stock(stock):
#     if stock < 0:
#         raise ValueError("Stock cannot be negative")
#     return stock
#
# class Product:
#
#     def __init__(self, name, stock):
#         self.name = name
#         self.__stock = validate_stock(stock)
#
#     def get_stock(self):
#         return self.__stock
#
#     def set_stock(self, stock):
#         self.__stock = validate_stock(stock)
#
# product = Product("Дрель", 10)
#
# product.set_stock(20)
# print(product.get_stock())
#
# product.set_stock(0)
# print(product.get_stock())
#
# try:
#     product.set_stock(-5)
# except ValueError:
#     print("Ошибка")
#
# print(product.get_stock())

# Теперь проверим, насколько ты самостоятельно можешь применять @property.
#
# Необходимо реализовать класс ProductDiscount, который управляет скидкой на товар.
# Требования
# - Публичный атрибут name.
# - Приватный атрибут __discount.
# - Получение скидки через @property.
# - Изменение скидки через setter.
# - Допустимый диапазон скидки — от 0 до 100 включительно.
# - При недопустимом значении вызывается ValueError.
# - Валидация выполняется при создании и изменении объекта без дублирования кода.

# class ProductDiscount:
#     def __init__(self, name, discount):
#         self.name = name
#         self.discount = discount
#
#     @property
#     def discount(self):
#         return self.__discount
#
#     @discount.setter
#     def discount(self, value):
#         if value < 0:
#             raise ValueError("Discount cannot be negative")
#         elif value > 100:
#             raise ValueError("Discount cannot be greater than 100")
#         self.__discount = value

# product = ProductDiscount("Дрель", 10)
#
# print(product.discount)  # 10
#
# product.discount = 25
# print(product.discount)  # 25
#
# product_1 = ProductDiscount("Шуруповерт", 0)
#
# print(product_1.discount)
#
# product_2 = ProductDiscount("Клей", 100)
#
# print(product_2.discount)

# product_3 = ProductDiscount("Шуруповерт", -1)
#
# print(product_3.discount)

# product_4 = ProductDiscount("Клей", 101)
#
# print(product_4.discount)
#
# product_1.discount = 100
# print(product_1.discount)
# product_2.discount = 0
# print(product_2.discount)
# # product_1.discount = -1
# # print(product_1.discount)
# product_2.discount = 101
# print(product_2.discount)






# class Product:
#
#     def __init__(self, name, stock):
#         self.name = name
#         self.stock = stock
#
#     @property
#     def stock(self):
#         return self.__stock
#
#     @stock.setter
#     def stock(self, value):
#         if value < 0:
#             raise ValueError("Stock cannot be negative")
#
#         self.__stock = value
#
# product = Product("Дрель", -10)
# print(product.stock)

# from rest_framework import serializers
#
#
# class ProductSerializer(serializers.Serializer):
#     name = serializers.CharField()
#     price = serializers.IntegerField(min_value=0)
#
#     # Твои методы create() и update()
#     def create(self, validated_data):
#         return dict(validated_data)
#
#     def update(self, instance, validated_data):
#         instance.update(validated_data)
#         return instance

# products = ["Дрель", "Пила", "Шуруповёрт"]
# prices = [150, 200, 100]
#
# def build_price_dict(products, prices):
#     result = dict(zip(products, prices))
#     return result
#
# def build_price_dict(products, prices):
#     return dict(zip(products, prices))
#
# print(build_price_dict(products, prices))