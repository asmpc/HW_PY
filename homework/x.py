'''
Дополнительные задачи
5.	Разработайте программу, имитирующую работу транспортного агентства.
Транспортное агентство имеет сеть филиалов в нескольких городах.
Транспортировка грузов осуществляется между этими городами тремя видами транспорта:
автомобильным, железнодорожным и воздушным. Любой вид транспортировки имеет
стоимость единицы веса на единицу пути и скорость доставки.
Воздушный транспорт можно использовать только между крупными городами, этот вид самый скоростной и самый дорогой.
Железнодорожный транспорт можно использовать между крупными и средними городами, этот вид самый дешевый.
Автомобильный транспорт можно использовать между любыми городами.
Заказчики через случайные промежутки времени обращаются в один из филиалов транспортного агентства с
заказом на перевозку определенной массы груза и возможным пожеланием о скорости/цене доставки.
Транспортное агентство организует отправку грузов одним из видов транспорта с учетом пожеланий клиента.

-Доход транспортного агентства, в том числе с разбивкой по видам транспорта и городам.
-Среднее время доставки груза, в том числе с разбивкой по видам транспорта и городам.
-Список исполняемых заказов с возможность сортировки по городам, видам транспорта, стоимости перевозки.
'''

from abc import ABC, abstractmethod

class Route(ABC):
    @abstractmethod
    def route(self, rway: int = 1):
        pass

class FlyRoute(Route):
    __price = {'km':1000, "price":400}
    __time = {"hours": 1, "km": 350}

    def __init__(self, rway: int, weight: float):
        self.rway = rway
        self.weight = weight


    def route(rway: int , weight: float, price = __price, time = __time ):
        if rway < 1000:
            return f"Авиа перевозки доступны от 1000км, воспользуйтесь другими видами транспорта"
        else:
            cost = rway / price['km'] * price["price"] * weight
            tm = rway / time["km"]
            tm = round(tm)
            return f'Цена доставки Авиа - {cost}, Время доставки - {tm} час.'

class TrainRoute(Route):
    __price = {'km':1000, "price":200}
    __time = {"hours": 1, "km": 100}

    def __init__(self, rway: int, weight: float):
        self.rway = rway
        self.weight = weight


    def route(rway: int, weight: float, price = __price, time = __time ):
        if rway < 300:
            return f"ЖД перевозки доступны от 300км, воспользуйтесь другими видами транспорта"
        else:
            cost = rway / price['km'] * price["price"] * weight
            tm = rway / time["km"]
            tm = round(tm)
            return f'Цена доставки ЖД - {cost}, Время доставки - {tm} час.'

class CarRoute(Route):
    __price = {'km':1000, "price":100}
    __time = {"hours": 1, "km": 50}

    def __init__(self, rway: int, weight: float):
        self.rway = rway
        self.weight = weight


    def route(rway: int = 1, weight: float = 1 , price = __price, time = __time ):
        cost = rway / price['km'] * price["price"] * weight
        tm = rway / time["km"]
        tm = round(tm)
        return f'Цена доставки Авто - {cost}, Время доставки - {tm} час.'


class TransportCompany(object):
    cnst = 74.057
    dct_branch = {}
    lst_branch = []

    def __init__(self, fname: str, coord: list):
        self.fname = fname
        self.lst_branch.append(fname)
        self.coord = coord
        self.dct_branch[fname] = coord


    def get_branch(self):
        return self.dct_branch[self.fname]

    def way(self, coord1: list, coord2: list):
        rway = round(((abs(coord1[0] - coord2[0])) ** 2 + (
            abs(coord1[-1] - coord2[-1])) ** 2) ** (1 / 2) * self.cnst)
        return rway

class Bid(TransportCompany):
    pass



# Создание филиалов ТК, географические координаты (градусы и минуты)
Moscow = TransportCompany(fname='Moscow', coord= [55.45 , 37.37])
Ufa = TransportCompany(fname='Ufa', coord=[54.42, 55.57])
Piter = TransportCompany(fname='Piter', coord=[59.93, 30.31])
# Список филиалов компании
# print(TransportCompany.lst_branch)

# получаем координаты
getMoscow = Moscow.get_branch()
getUfa = Ufa.get_branch()
getPiter = Piter.get_branch()
# и рассчитываем расстояние между филиалами
m_u = Moscow.way(getMoscow, getUfa)
m_p = Moscow.way(getMoscow, getPiter)
p_u = Moscow.way(getPiter, getUfa)


# расчет перевозки самолетом
cost_m_u = FlyRoute.route(rway=m_u, weight=125)
print(cost_m_u)
cost_m_p = FlyRoute.route(rway=m_p, weight=125)
print(cost_m_p)
cost_p_u = FlyRoute.route(rway=p_u, weight=125)
print(cost_p_u)

# расчет перевозки поездом
cost_m_u = TrainRoute.route(rway=m_u, weight = 125)
print(cost_m_u)
cost_m_p = TrainRoute.route(rway=m_p, weight = 125)
print(cost_m_p)
cost_p_u = TrainRoute.route(rway=p_u, weight = 125)
print(cost_p_u)

# расчет перевозки автотранспортом
cost_m_u = CarRoute.route(rway=m_u, weight = 125)
print(cost_m_u)
cost_m_p = CarRoute.route(rway=m_p, weight = 125)
print(cost_m_p)
cost_p_u = CarRoute.route(rway=p_u, weight = 125)
print(cost_p_u)















