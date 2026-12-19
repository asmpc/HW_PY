import os

# os.getcwd() — узнать текущую рабочую директорию
# current_directory = os.getcwd()
# print(f"Сейчас мой скрипт работает отсюда: {current_directory}")

# os.listdir() — посмотреть, что находится в папке
# Если вызвать без аргументов, покажет содержимое текущей папки
# whats_inside = os.listdir()
# print("Внутри этой папки лежат:")
# print(whats_inside)

# Можно заглянуть и в любую другую папку, просто передав ей путь в качестве аргумента:
# os.listdir('C:/Users/asmpc')

# os.chdir() — сменить текущую директорию
# print(f"Сначала я здесь: {os.getcwd()}")

# 'Переходим' в папку data (она должна быть внутри текущей директории)
# os.chdir('Test')
#
# print(f"Теперь я здесь: {os.getcwd()}")

# Возвращаемся на один уровень вверх
# os.chdir('..')
# print(f"И снова я здесь: {os.getcwd()}")

# os.mkdir() — создать одну папку

# Создаст папку 'reports' прямо здесь
# os.mkdir('reports')

# os.makedirs() — создать сразу несколько папок
# Эта команда создаст и 'archive', и вложенную в нее '2025', и 'photos'
# os.makedirs('archive/2025/photos')

# os.rmdir() — удалить пустую папку
# os.rmdir('reports')

# os.rename() — переименовать или переместить файл
# Простое переименование:
# os.rename('old_name.txt', 'new_name.txt')

# Перемещение файла: Если вторым аргументом указать путь в другую папку, файл переедет туда.
# Перемещаем наш файл в папку 'archive'
# os.rename('new_name.txt', 'archive/new_name.txt')

# os.remove() — удалить файл
# Удаляем файл, который только что переместили
# os.remove('archive/new_name.txt')

# ВНИМАНИЕ! ОЧЕНЬ ВАЖНЫЙ БЛОК!
# Команды os.remove() и os.rmdir() удаляют файлы и папки НАВСЕГДА.
# Они не перемещают их в Корзину. Отменить это действие нельзя.
# Один неверный шаг в цикле — и можно случайно снести половину рабочего стола.
#
# Золотое правило: прежде чем запускать скрипт, который что-то удаляет,
# сначала замените os.remove(path) на print(f"Собираюсь удалить: {path}").
# Запустите, посмотрите на список и только потом, будучи на 100% уверенным, возвращайте команду удаления.
# Не рискуйте.

# Путь к файлу: магия os.path

# os.path.join() — правильный способ собирать пути
# Забудьте про склеивание строк со слэшами. Навсегда.
# Вместо этого используйте os.path.join().
# Эта функция сама понимает, на какой операционной системе она запущена, и подставляет правильный разделитель.

# Просто перечисляем части пути через запятую
# folder = 'documents'
# filename = 'report.docx'

# os.path.join() сделает всю грязную работу за нас
# full_path = os.path.join('C:', 'Users', 'User', folder, filename)

# print(full_path)
# На Windows выведет: C:\Users\User\documents\report.docx
# На Linux вывело бы: C:/Users/User/documents/report.docx (с правильными слэшами)

# os.path.basename(path) — возвращает имя файла.
# os.path.dirname(path) — возвращает путь к директории.

# full_path = '/home/user/documents/report.docx'
#
# filename = os.path.basename(full_path)
# print(f"Имя файла: {filename}") # Выведет: Имя файла: report.docx
#
# directory = os.path.dirname(full_path)
# print(f"Путь к папке: {directory}") # Выведет: Путь к папке: /home/user/documents

# os.path.exists(path) — самая частая проверка. Возвращает True,
# если путь (файл или папка) существует, и False, если нет.
# os.path.isfile(path) — возвращает True, только если это существующий файл.
# os.path.isdir(path) — возвращает True, только если это существующая папка.

# path_to_check = 'archive'
#
# if os.path.exists(path_to_check):
#     print(f"Путь '{path_to_check}' существует.")
#     if os.path.isdir(path_to_check):
#         print("И это папка!")
#     elif os.path.isfile(path_to_check):
#         print("И это файл!")
# else:
#     print(f"Пути '{path_to_check}' не существует. Давайте создадим папку.")
#     os.makedirs(path_to_check)

# Пример
# import os
# import shutil # Этот модуль мы не проходили, но его метод move надежнее для перемещения
#
# # 1. УКАЖИТЕ ПУТЬ К ВАШЕЙ ПАПКЕ ДЛЯ СОРТИРОВКИ!
# # ВАЖНО: Используйте двойные слэши \\ для Windows или одинарные / для Linux и macOS
# PATH_TO_SORT = "C:\\Users\\YourUser\\Downloads\\TestFolder" # <-- ИЗМЕНИТЕ ЭТОТ ПУТЬ
#
# # 2. Получаем список всех файлов и папок в директории
# all_items = os.listdir(PATH_TO_SORT)
#
# # 3. Проходимся по каждому элементу
# for item in all_items:
#     # Собираем полный путь к файлу, чтобы с ним можно было работать
#     item_full_path = os.path.join(PATH_TO_SORT, item)
#
#     # 4. Проверяем, что это файл, а не папка
#     if os.path.isfile(item_full_path):
#         try:
#             # 5. Получаем расширение файла в нижнем регистре
#             extension = item.split('.')[-1].lower()
#
#             # 6. Определяем, в какую папку положить файл
#             target_folder = ''
#             if extension in ['jpg', 'jpeg', 'png', 'gif', 'bmp']:
#                 target_folder = 'Images'
#             elif extension in ['pdf', 'docx', 'doc', 'txt', 'xlsx']:
#                 target_folder = 'Documents'
#             elif extension in ['zip', 'rar', '7z']:
#                 target_folder = 'Archives'
#             else:
#                 target_folder = 'Other'
#
#             # Собираем путь к целевой папке
#             target_folder_path = os.path.join(PATH_TO_SORT, target_folder)
#
#             # 7. Проверяем, существует ли папка. Если нет - создаем.
#             if not os.path.exists(target_folder_path):
#                 os.makedirs(target_folder_path)
#                 print(f"Создана папка: {target_folder}")
#
#             # 8. Перемещаем файл
#             # Используем shutil.move, он корректно работает между разными дисками
#             # и в целом более предсказуем, чем os.rename для перемещения
#             shutil.move(item_full_path, target_folder_path)
#             print(f"Файл '{item}' перемещен в папку '{target_folder}'")
#
#         except Exception as e:
#             # На случай, если у файла нет расширения или возникла другая ошибка
#             print(f"Не удалось обработать файл '{item}'. Ошибка: {e}")
#
# print("\nСортировка завершена!")