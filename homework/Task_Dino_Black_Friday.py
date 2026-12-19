'''
B. Дино и чёрная пятница
Параметр	Значение
Ограничение времени	1 с
Ограничение памяти	256 Мб
Ввод	стандартный ввод или input.txt
Вывод	стандартный вывод или output.txt


Онлайн-магазин решил устроить масштабную распродажу в чёрную пятницу. В момент распродажи нагрузка на сервис резко
возрастает — он может не справиться.
Дино поручили настроить лимит подключений. Магазин обслуживают несколько серверов. Каждый сервер отвечает
за определённый диапазон IPv4-адресов и может одновременно обслуживать ограниченное количество пользователей.
Для каждого сервера задано правило в формате CIDR и максимальное количество одновременных подключений.
Каждый пользователь пытается получить доступ в течение заданного целочисленного интервала времени,
включая границы [start, end].
В каждый момент времени от start до end включительно пользователь может попытаться подключиться к одному
из подходящих серверов. Если у такого сервера есть свободный слот, пользователь получает доступ и занимает
этот слот до момента end включительно.
Если за весь интервал ни на одном подходящем сервере не появился свободный слот, пользователь получает отказ.
Выбор сервера
- Правило сервера подходит пользователю, если его IPv4-адрес принадлежит сети, заданной соответствующим CIDR.
- Одному пользователю могут подходить несколько правил. Они проверяются в порядке возрастания длины префикса:
/0, /1, /2, … /32.
- Например, правило с префиксом /8 проверяется раньше правила с префиксом /16.
- Если на первом подходящем сервере нет свободного слота, проверяется следующее подходящее правило.
Пользователь подключается к первому подходящему серверу, на котором есть свободный слот.
- Если в один момент времени несколько пользователей претендуют на один и тот же слот, преимущество
получает пользователь с численно меньшим IPv4-адресом.
- IPv4-адрес сравнивается как беззнаковое 32-битное число. Например: 10.0.0.1 < 10.0.0.2 < 10.0.1.1.
Необходимо определить результат подключения каждого пользователя.
Формат ввода
Сначала вводятся:
- p — количество правил, 1 ≤ p ≤ 10⁴;
- u — количество пользователей, 1 ≤ u ≤ 10⁴.
В примерах p и u вводятся на отдельных строках.
Далее идут p правил. Каждое содержит через запятую:
- IP-адрес в формате CIDR, например 192.168.1.0/24;
- n — максимальное количество одновременных пользователей для этого правила, 1 ≤ n ≤ 1000.
Далее идут u пользователей. Каждая строка содержит через запятую:
- IPv4-адрес пользователя, например 192.168.1.100;
- start — время начала обращения, 1 ≤ start ≤ 10000;
- end — время конца обращения, start < end ≤ 10000.
Записи пользователей отсортированы по возрастанию по тройке параметров (start, end, IP).
Формат вывода
Для каждого пользователя выведите одну строку — IP пользователя и статус через пробел,
сохраняя порядок пользователей во входных данных.
Возможные статусы:
- SUCCESS — пользователь получил доступ;
- REJECT — пользователь не получил доступ.
Например:
192.168.1.0 SUCCESS
Пример 1
Ввод
2
3
192.168.1.0/24,1
10.0.0.0/8,10
10.0.0.50,1,3
192.168.1.100,1,5
192.168.1.101,2,6
Вывод
10.0.0.50 SUCCESS
192.168.1.100 SUCCESS
192.168.1.101 SUCCESS
Пример 2
Ввод
5
5
192.168.1.0/24,1
192.168.1.64/26,1
192.168.1.96/27,1
192.168.1.112/28,1
192.168.1.120/29,1
192.168.1.1,1,2
192.168.1.113,1,2
192.168.1.97,1,5
192.168.1.65,1,10
192.168.1.121,1,111
Вывод
192.168.1.1 SUCCESS
192.168.1.113 SUCCESS
192.168.1.97 SUCCESS
192.168.1.65 SUCCESS
192.168.1.121 SUCCESS
Пример 3
Ввод
3
2
10.0.0.0/8,1
10.1.0.0/16,1
10.0.0.0/16,1
10.1.1.1,5,6
10.1.1.2,5,6
Вывод
10.1.1.1 SUCCESS
10.1.1.2 SUCCESS
Примечание
Пользователь, подключившийся в момент t, занимает слот во все моменты времени от t до end включительно.
Для каждого целочисленного момента времени действия выполняются в следующем порядке:
1. Освобождаются слоты пользователей, у которых интервал подключения уже закончился.
2. Рассматриваются все ещё не подключённые пользователи, для которых t ∈ [start, end].
3. Пользователи рассматриваются в порядке возрастания числового значения IP-адреса.
4. Для каждого пользователя подходящие правила проверяются в порядке возрастания длины префикса.
5. Если свободный слот найден, пользователь получает доступ и больше не участвует в последующих попытках.
6. Если к моменту end пользователь не подключился, он получает отказ.
'''

# p = int(input())  # Количество правил.
# u = int(input())  # Количество пользователей.
#
# rules = []
#
# for _ in range(p):
#     rule = input()
#     cidr, capacity = rule.split(",")
#     rules.append((cidr, int(capacity)))
#
# users = []
# for _ in range(u):
#     user = input()
#     ip, start, end = user.split(",")
#     users.append((ip, int(start), int(end)))
#
# def ip_to_number(ip):
#     a, b, c, d = map(int, ip.split("."))
#     number = a * 256 ** 3 + b * 256 ** 2 + c * 256 + d
#     return number
#
# def belongs_to_network(user_ip, cidr):
#     ip, prefix = cidr.split("/")
#     network_key = ip_to_number(ip) // (2**(32 - int(prefix)))
#     # network_key = ip_to_number(ip) >> (32 - int(prefix))
#     user_key = ip_to_number(user_ip) // (2**(32 - int(prefix)))
#     # user_key = ip_to_number(user_ip) // (2 ** (32 - int(prefix))
#     return network_key == user_key
#
# def get_prefix(rule):
#     cidr = rule[0]
#     ip, prefix = cidr.split("/")
#     return int(prefix)
#
# rules.sort(key=get_prefix)
#
# free_slots = []
#
# for cidr, capacity in rules:
#     free_slots.append(capacity)
#
# user_order = []
#
# for i in range(len(users)):
#     user_order.append(i)
#
# def get_ip_by_index(i):
#     user = users[i]
#     ip = user[0]
#     return ip_to_number(ip)
#
# user_order.sort(key=get_ip_by_index)
#
# connected = [False] * len(users)
# releases = []
#
# for current_time in range(1, 10001):
#     # 1. Сначала освобождаем места.
#     pending = []
#
#     for release_time, server_id in releases:
#         if release_time <= current_time:
#             free_slots[server_id] += 1
#         else:
#             pending.append((release_time, server_id))
#
#     releases = pending
#
#     # 2. Затем рассматриваем подключения.
#     for user_id in user_order:
#         user = users[user_id]
#         start = user[1]
#         end = user[2]
#
#         if start <= current_time <= end and connected[user_id] is False:
#             for i in range(len(rules)):
#                 cidr = rules[i][0]
#
#                 if belongs_to_network(user[0], cidr) and free_slots[i] > 0:
#                     free_slots[i] -= 1
#                     connected[user_id] = True
#                     releases.append((end + 1, i))
#                     break
#
# for user_id in range(len(users)):
#     ip = users[user_id][0]
#     if connected[user_id] is True:
#         print(ip, "SUCCESS")
#     else:
#         print(ip, "REJECT")

# !!!
# уменьшаем время проходов!
# для каждого пользователя сохраняем подходящие серверы, чтобы не делать каждый раз проверку всех!
p = int(input())  # Количество правил.
u = int(input())  # Количество пользователей.

rules = []

for _ in range(p):
    rule = input()
    cidr, capacity = rule.split(",")
    rules.append((cidr, int(capacity)))

users = []
for _ in range(u):
    user = input()
    ip, start, end = user.split(",")
    users.append((ip, int(start), int(end)))

def ip_to_number(ip):
    a, b, c, d = map(int, ip.split("."))
    number = a * 256 ** 3 + b * 256 ** 2 + c * 256 + d
    return number

def belongs_to_network(user_ip, cidr):
    ip, prefix = cidr.split("/")
    network_key = ip_to_number(ip) // (2**(32 - int(prefix)))
    # network_key = ip_to_number(ip) >> (32 - int(prefix))
    user_key = ip_to_number(user_ip) // (2**(32 - int(prefix)))
    # user_key = ip_to_number(user_ip) // (2 ** (32 - int(prefix))
    return network_key == user_key

def get_prefix(rule):
    cidr = rule[0]
    ip, prefix = cidr.split("/")
    return int(prefix)

rules.sort(key=get_prefix)

free_slots = []

for cidr, capacity in rules:
    free_slots.append(capacity)

user_order = []

for i in range(len(users)):
    user_order.append(i)

def get_ip_by_index(i):
    user = users[i]
    ip = user[0]
    return ip_to_number(ip)

user_order.sort(key=get_ip_by_index)

connected = [False] * len(users)
releases = []

# уменьшаем время проходов, исключаем время когда серверы заняты
event_times = set()

for user in users:
    event_times.add(user[1])
    event_times.add(user[2] + 1)

event_times = sorted(event_times)

# для каждого пользователя сохраняем подходящие серверы, чтобы не делать каждый раз проверку всех!
suitable_servers = []

for user in users:
    suitable_servers.append([])

for user_id in range(len(users)):
    ip = users[user_id][0]

    for server_id in range(len(rules)):
        cidr = rules[server_id][0]

        if belongs_to_network(ip, cidr):
            suitable_servers[user_id].append(server_id)

# составляем расписание приходов — словарь:
arrivals = {}

for user_id in range(len(users)):
    start = users[user_id][1]

    if start not in arrivals:
        arrivals[start] = []

    arrivals[start].append(user_id)

waiting = []

for current_time in event_times: # изменили проход только по моментам
    # 1. Сначала освобождаем места.
    pending = []

    for release_time, server_id in releases:
        if release_time <= current_time:
            free_slots[server_id] += 1
        else:
            pending.append((release_time, server_id))

    releases = pending

    if current_time in arrivals:
        for user_id in arrivals[current_time]:
            waiting.append(user_id)

    waiting.sort(key=get_ip_by_index)

    # 2. Затем рассматриваем подключения.
    still_waiting = []

    for user_id in waiting:
        user = users[user_id]
        start = user[1]
        end = user[2]

        if start <= current_time <= end and connected[user_id] is False:
            for i in suitable_servers[user_id]:
                if free_slots[i] > 0:
                    free_slots[i] -= 1
                    connected[user_id] = True
                    releases.append((end + 1, i))
                    break

        # Попытка закончилась. Решаем, нужно ли ждать дальше.
        if connected[user_id] is False and end > current_time:
            still_waiting.append(user_id)

    # Все ожидающие обработаны — сохраняем только оставшихся.
    waiting = still_waiting

for user_id in range(len(users)):
    ip = users[user_id][0]
    if connected[user_id] is True:
        print(ip, "SUCCESS")
    else:
        print(ip, "REJECT")





