def bank_account(balance, action, amount = 0):
    if action == "пополнить":
        balance = balance + amount
        print("Вы пополнили счет на", amount)
        return balance
    elif action == "снять":
        if balance >= amount:
            balance = balance - amount
            print("Вы сняли ", amount)
        elif balance < amount:
                print("Недостаточно средств")
        return balance
    elif action == "проверить":
        print("Ваш баланс:", balance)
        return balance
    else:
        print ("Неизвестное действие")



balance = 1000
balance = bank_account(balance, "снять", 200)
balance = bank_account(balance, "пополнить", 500)
balance = bank_account(balance, "пополнить", 1500)
balance = bank_account(balance, "снять", 400)
balance = bank_account(balance, "проверить")
balance = bank_account(balance, "пополнить", 100)
balance = bank_account(balance, "снять", 300)
balance = bank_account(balance, "снять", 400)
balance = bank_account(balance, "пополнить", 999)
balance = bank_account(balance, "проверить")