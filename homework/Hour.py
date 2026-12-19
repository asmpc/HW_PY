for i in range(50):
    if i < 5:
        print('Доброй ночи 🌙')
    elif i >= 5 and i < 12:
        print('Доброе утро ☀️')
    elif i >= 12 and i < 18:
        print('Добрый день 🌤')
    elif i >= 18 and i < 23:
        print('Добрый вечер 🌇')
    elif i >= 23 and i <= 24:
        print('Доброй ночи 🌙')
    else:
        i = i % 24
        if i < 5:
            print('Доброй ночи 🌙')
        elif i >= 5 and i < 12:
            print('Доброе утро ☀️')
        elif i >= 12 and i < 18:
            print('Добрый день 🌤')
        elif i >= 18 and i < 23:
            print('Добрый вечер 🌇')
        else:
            print('Доброй ночи 🌙')