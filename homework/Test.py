import os
import json

from IPython.utils.PyColorize import pride_theme

# 7.	Ведомость студентов, сдававших сессию, содержит ФИО и оценки по четырем предметам.
# Вывести список студентов, сдавших сессию со средним баллом больше 7.
# Пример файла student_grades.json

os.chdir('/files')

path = "student_grades.json"
mode = "r"
with open(file=path,mode=mode,encoding='Utf-8') as file:
    data = json.load(file)
    dct_n = {}
    for student in data:
        for item in student.values():
            if type(item) != list:
                keys = item
            else:
                values = item
                avg = sum(values) / len(values)
        # проверка условия, что средний бал больше 7
        if avg > 7:
            dct_n[keys] = avg

    print(dct_n)