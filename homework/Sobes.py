# #1.
# func = [lambda : i for i in range(3)]
# result = [func() for func in func]
# print result
# #2.
# func = (lambda : i for i in range(3))
# result = [func() for func in func]
# print result

# functions = (lambda: i for i in range(3))
#
# saved = list(functions)
# print(saved)
#
# def decorator(func):
#     def wrapper(*args, **kwargs):
#         print("до оборачивания")
#         func(*args, **kwargs)
#         print('после оборачивания')
#     return wrapper
#
#
# @decorator
# def func():
#     print("func")
#
# func()

# def count_statuses(statuses):
#     count = dict()
#     for status in statuses:
#         if status not in count:
#             count[status] = 1
#         else:
#             count[status] += 1
#     return count
#
# statuses = [
#     "new",
#     "paid",
#     "new",
#     "cancelled",
#     "paid",
#     "new",
# ]
#
# count = count_statuses(statuses)
#
# print(count)

# SELECT id, status, total_price
# FROM orders_order
# WHERE status = 'processing'
# ORDER BY total_price DESC

# SELECT name, price_byn
# FROM products
# WHERE is_active = True and price_byn >= 100
# ORDER by price_byn DESC

# from import Q
#
# class Reader(models.Model):
#     name = models.CharField(max_length=100)
#     age = models.IntegerField()
#
# qs = Reader.objects.filter(Q(name__icontains='Ив') & Q(age__gte=18)).order_by('age')
#
# print(qs)