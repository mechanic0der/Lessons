import time


from black.nodes import is_async_stmt_or_funcdef
from fontTools.misc.cython import returns
from openpyxl.utils import coordinate_to_tuple
from copy import deepcopy
from random import randint
from abc import ABC,abstractmethod
from math import pi
from dataclasses import dataclass


def check_even(number: int):
    """ 📌 Задача 1. Чётный или нечётный

    Необходимо написать функцию:
    `check_even(number)`

    Функция должна принимать число и с помощью тернарного оператора возвращать строку "Чётное" или "Нечётное".

    Пример:
    print(check_even(4))
    print(check_even(7))
    print(check_even(0))

    Ожидаемый вывод:
    Чётное
    Нечётное
    Чётное
    """
    numbers = "Чётное" if number % 2 == 0 else "Нечётное"
    return numbers


def lab_access(name):
    """📌 Задача 2. Пропуск в лабораторию

Необходимо написать функцию:
lab_access(name)

Функция должна с помощью тернарного оператора вернуть строку "Добро пожаловать, Артём!" если имя равно "Артём", и "Доступ запрещён" в любом другом случае.

Пример:
print(lab_access("Артём"))
print(lab_access("Иван"))

Ожидаемый вывод:
Добро пожаловать, Артём!
Доступ запрещён
"""
    entrance = "Добро пожаловать, Артём" if name == "Артём" else "Доступ запрещён"
    return entrance


def robot_zone(distance):
    """
    📌 Задача 3. Датчик робота

Необходимо написать функцию:
robot_zone(distance)

Функция принимает расстояние в сантиметрах и с помощью тернарного оператора возвращает:
- "СТОП" — если расстояние меньше 10
- "ЕДЕМ" — если расстояние 10 и больше

Пример:
print(robot_zone(5))
print(robot_zone(25))
print(robot_zone(10))

Ожидаемый вывод:
СТОП
ЕДЕМ
ЕДЕМ
    """
    movement = "ЕДЕМ" if distance >= 10 else "СТОП"
    return movement


def check_part(parts, part_name):
    """
📌 Задача 4. Инвентарь

Необходимо написать функцию:
check_part(parts, part_name)

Функция принимает список деталей `parts` и название детали `part_name`. С помощью тернарного оператора возвращает:
- "Есть в наличии" — если деталь есть в списке
- "Нет в наличии" — если детали нет

Пример:
parts = ["мотор", "датчик", "кабель", "колесо"]

print(check_part(parts, "мотор"))
print(check_part(parts, "камера"))

Ожидаемый вывод:
Есть в наличии
Нет в наличии

    """
    presence = "Есть в наличии" if part_name in parts else "Нет в наличии"
    return presence


def minecraft(coordinates: tuple):
    """
    📌 Задача 1. Координаты дома
У дома в minecraft есть координаты – они хранятся в кортеже.
Необходимо распаковать кортеж в три отдельные переменные: x, y, z
Затем вывести каждую координату на отдельной строке.
    """
    x,y,z = coordinates
    return f"координаты дома x = {x},y = {y},z = {z}",


def commands(command: list):
    """
    📌 Задача 2. Команда разработчиков
Список содержит имена трёх участников команды. Необходимо распаковать список в три переменные: lead, developer, tester. Затем вывести каждого в формате, указанном ниже.

Ожидаемый вывод:
Лид: Артём
Разработчик: Максим
Тестировщик: Катя
    """
    lead, developer, tester = command
    return f"Лид: {lead}\nРазработчик: {developer}\nТестировщик: {tester}"


def squares():
    """
    📌 Задача 3. Таблица квадратов
Необходимо с помощью list comprehension и range создать список квадратов чисел от 1 до 10.

Ожидаемый вывод:
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
    """
    line = [i ** 2 for i in range(1,11)]
    return line


def details(parts):
    line = [i.upper() for i in parts]
    return line


def check_battery(charge):
    """
    📌 Задача 1. Заряд батареи
Необходимо написать функцию:
check_battery(charge)
Функция принимает заряд батареи в процентах и с помощью тернарного оператора возвращает:
"Заряд в норме" — если заряд 20 и выше
"Зарядите батарею!" — если заряд меньше 20
Пример:
print(check_battery(85))
print(check_battery(15))
print(check_battery(20))
Ожидаемый вывод:
Заряд в норме
Зарядите батарею!
Заряд в норме
    """
    battery = "Заряд в норме" if charge >= 20 else "Зарядите батарею!"
    return battery


def check_password(password):
    """
    📌 Задача 2. Пароль
Необходимо написать функцию:
check_password(password)
Функция принимает строку и с помощью тернарного оператора возвращает:
"Вход разрешён" — если длина пароля 8 символов и больше
"Пароль слишком короткий" — если меньше 8 символов
Пример:
print(check_password("qwerty"))
print(check_password("qwerty123"))
print(check_password("12345678"))
Ожидаемый вывод:
Пароль слишком короткий
Вход разрешён
Вход разрешён
    """
    password2 = "Вход разрешён" if len(password) >= 8 else "Пароль слишком короткий"
    return password2


def multiples_3():
    """
    📌 Задача 3. Числа кратные 3
Необходимо с помощью list comprehension и range создать список чисел от 1 до 30, которые делятся на 3 без остатка.
Ожидаемый вывод:
[3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
    """
    line = [i for i in range(1,31) if i % 3 == 0]
    return line


def len_text(words):
    """
    📌 Задача 4. Длина каждого слова
Дан список слов. Необходимо с помощью list comprehension создать новый список, где каждый элемент — это длина соответствующего слова.
Пример:
words = ["робот", "EV3", "датчик", "мотор", "экран"]
Ожидаемый вывод:
[5, 3, 6, 5, 5]
    """
    number = [len(i) for i in words]
    return number


def excellent_students(grades):
    """
    📌 Задача 5. Фильтр отличников
Дан список оценок. Необходимо с помощью list comprehension создать новый список, в котором останутся только оценки 5, и заменить каждую на строку "Отлично".
Пример:
grades = [4, 5, 3, 5, 4, 5, 2, 5]
Ожидаемый вывод:
['Отлично', 'Отлично', 'Отлично', 'Отлично']
    """
    line = ["Отлично" for i in grades if i == 5]
    return line


area = lambda a,b: a*b


drop_last = lambda line_int:line_int // 10


max3 = lambda a,b,c: max(a,b,c)


full_name = lambda a,b: a.capitalize()+" "+b.capitalize()


def average(*args):
    """
    📌 Задача 5. Средний балл
Необходимо написать функцию:
average(*args)
Функция принимает любое количество оценок и возвращает их среднее значение, округлённое до 2 знаков после запятой. Использовать round().
Пример:
print(average(5, 4, 3, 5, 4))
print(average(3, 3, 4))
print(average(5, 5, 5, 5))
Ожидаемый вывод:
4.2
3.33
5.0
    """
    if not args:  # на случай, если оценок нет — чтобы не делить на ноль
        return 0
    return round(sum(args) / len(args), 2)


def part_card(**kwargs):
    """
    📌 Задача 6. Карточка детали
Необходимо написать функцию:
part_card(**kwargs)
Функция принимает характеристики детали и выводит каждую в формате ключ: значение. В конце выводит общее количество характеристик.
Пример:
part_card(name="Мотор",type="большой",voltage=9,rpm=160)
Ожидаемый вывод:
name: Мотор
type: большой
voltage: 9
rpm: 160
Всего характеристик: 4
    """
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    print(f"Всего характеристик: {len(kwargs)}")


def number():
    """
    📌 Задача 1. Обработка чисел
Дан список:
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
Необходимо создать новый список:
для чётных чисел записать "чётное"
для нечётных чисел записать "нечётное"
Ожидаемый результат:
["нечётное", "чётное", "нечётное", "чётное", "нечётное", "чётное", "нечётное", "чётное"]
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    line = ["Чётное" if i % 2 == 0 else "Нечётное" for i in numbers]
    return line


def temperature():
    """
    📌 Задача 2. Температура
Дан список температур:
temperatures = [-10, 5, 18, -3, 25, 0, 12]
Необходимо создать новый список:
отрицательную температуру заменить на "мороз"
остальные значения оставить без изменений
Ожидаемый результат:
["мороз", 5, 18, "мороз", 25, 0, 12]
    """
    temperatures = [-10, 5, 18, -3, 25, 0, 12]
    line = ["Мороз" if i < 0 else i for i in temperatures]
    return line


def number_2():
    """
    📌 Задача 3. Квадраты чисел
Дан список:
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
Необходимо получить новый список, содержащий квадраты только нечётных чисел.
Ожидаемый результат:
[1, 9, 25, 49]
    """
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    line = [i ** 2 for i in numbers if i % 2 != 0]
    return line


def price():
    """
    📌 Задача 4. Цены товаров
Дан список цен:
prices = [500, 1200, 750, 3000, 450, 2000]
Необходимо создать новый список, в котором:
товары дешевле 1000 рублей остаются без изменений;
на товары стоимостью 1000 рублей и больше предоставляется скидка 20%. (Чтобы была скидка в 20% нужно умножить число на 0.8)
Ожидаемый результат:
[500, 960.0, 750, 2400.0, 450, 1600.0]
    """
    prices = [500, 1200, 750, 3000, 450, 2000]
    line = [i if i < 1000 else i * 0.8 for i in prices]
    return line


def dlin():
    """
    📌 Задача 5. Обработка слов
Дан список:
words = ["cat", "elephant", "dog", "computer", "sun", "python"]
Необходимо создать новый список:
если длина слова больше 4 символов — привести его к верхнему регистру;
если длина слова 4 или меньше — оставить слово как есть;
в новый список должны попасть только слова, содержащие букву "o".
    """
    words = ["cat", "elephant", "dog", "computer", "sun", "python"]
    line = [i.upper() if len(i) > 4 else i for i in words if "o" in i]
    return line


def score():
    """
    📌 Задача 6. Результат игрока
Дан список игроков с набранными очками:
scores = [120, 45, 300, 80, 510, 210, 15]
Необходимо создать новый список:
игроки с результатом 100 и больше получают "прошёл"
игроки с результатом меньше 100 получают "не прошёл"
при этом в новый список должны попасть только результаты игроков, набравших нечётное количество очков.
Ожидаемый результат:
["не прошёл", "прошёл", "прошёл"]
    """
    scores = [120, 45, 300, 80, 510, 210, 15]
    line = ["Прошёл" if i >= 100 else "Не прошёл" for i in scores if i % 2 != 0]
    return line


def minecraft_():
    invetory = [
        ["меч","щит"],
        ["зелье","еда"]
    ]
    invetory_2 = deepcopy(invetory)
    invetory_2[1].append("факел")
    invetory_2[0][0] = ["лук"]
    return invetory, invetory_2


def profile():
    players = [
    {
    "name": "Иван",
    "level": 10,
    "items": ["меч", "зелье"]
    },
    {
    "name": "Олег",
   "level": 7,
    "items": ["лук"]
    }
    ]
    players_2 = deepcopy(players)
    players_2[0]["level"] = 15
    players_2[0]["items"].append("щит")
    players_2.append({"name": "Анна",
                      "level": 7,
                      "items": ["лук"]
                      })
    return players, players_2


def else_in_for(numbers):
    for i in numbers:
        if i == 4:
            print("4 нашлась")
            break
    else:
        print("4 не найдена")


def copy_settings():
    settings = {
    "graphics": {
    "quality": "high",
    "resolution": [1920, 1080]
    },
    "sound": {
    "music": 80,
    "effects": 70
    }
    }
    settings_2 = deepcopy(settings)
    settings_2["graphics"]["quality"] = "low"
    settings_2["graphics"]["resolution"] = [1280,720]
    print(settings)
    print(settings_2)


shop = lambda price: price * 0.8


check = lambda word: "длинное"if len(word) >= 10 else "короткое"


def total_prices(*prices):
    print(sum(prices))


def poisk(parts):
    for i in parts:
        if i == "камера":
            return "Камера есть!"

    else:
        return "Камеры нет"




def i_dont_no(grades):
    for i in grades:
        if i == 2:
            return "Есть двойка!"

    else:
        return "Отличная неделя!"


def countdown(n):
    print(n)
    if n == 1:
        return "Пуск!"
    else:
        return countdown(n - 1)


def sum_to(n):
    if n == 0:
        return 0
    else:
        return n + sum_to(n - 1)


def count_parts(box):
    total = 0
    for i in box:
        if isinstance(i, int):
            total += i
        elif isinstance(i, list):
            total += count_parts(i)
    return total


box = [3, [2, 5], [1, [4, 2]], 6]
(count_parts(box))


def count_depth(folder):
    max_depth = 1

    for item in folder:
        if isinstance(item, list):
            current_depth = 1 + count_depth(item)
            max_depth = max(max_depth, current_depth)

    return max_depth

folder = ["файл1.txt", ["файл2.txt", ["файл3.txt"]], "файл4.txt"]
(count_depth(folder))


def shoot(name):
    print(f"{name} стреляет!")

def super_attack(name):
    print(f"{name} использует супер!")

def heal(name):
    print(f"{name} лечится!")


actions = [shoot, super_attack, heal]

br_name = "Спайк"


def to_upper(text):
    return text.upper()

def to_lower(text):
    return text.lower()

def apply(func, text):
    return func(text)


def square(n):
    return n ** 2

def cube(n):
    return n ** 3
math_ops = {
    "square": square,
    "cube": cube
}


def cheap(prices):
    return prices * 0.9


def city(cities):
    return len(cities)


def age(ages):
    return ages >= 18


def i_dont_no_2(words):
    return len(words) > 0


sorted_numbers = lambda x: x % 3


word = lambda x:x[1]


def decorator(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"время выполнения функции {end-start}")
        return result
    return wrapper

@decorator
def poisc(parts):
    for i in parts:
        if i.lower() == "камера":
            return "Камера есть!"

    else:
        return "Камеры нет"

@decorator
def i_dont_know_3(tttttt:str):
    return tttttt.upper()


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} | {self.author} | {self.pages} стр."

class Player:
    def __init__(self, name, level, score):
        self.name = name
        self.level = level
        self.score = score

    def info(self):
        return f"{self.name} (ур. {self.level}, {self.score} очков)"


    def level_up(self):
        self.level += 1


class Thermometer:
    def __init__(self, celsius):
        self._celsius = celsius


    @property
    def celsius(self):
        return self._celsius


    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


class User:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


    @property
    def initials(self):
        first_initial = self.first_name[0]
        last_initial = self.last_name[0]
        return f"{first_initial}.{last_initial}."

    @property
    def is_valid(self):
        return bool(self.first_name and self.last_name)


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Сумма пополнения должна быть положительной.")
            return
        self.balance += amount
        print(f"Пополнение: +{amount}. Баланс: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Сумма снятия должна быть положительной.")
            return
        if amount > self.balance:
            print(f"Недостаточно средств. Баланс: {self.balance}")
            return
        self.balance -= amount
        print(f"Снятие: -{amount}. Баланс: {self.balance}")


class Account:
    def __init__(self,balance):
        self.__balance = balance


    @property
    def get_balance(self):
        return self.__balance


    def set_balance(self,b):
        if b < 0:
            return "значение отрицательное"
        else:
            self.__balance = b




class GameCharacter:
    game_name = "Python Legends"
    characters_created = 0

    def __init__(self, name):
        self.name = name
        self._health = 100
        self.__experience = 0
        self.inventory = []
        GameCharacter.characters_created += 1


    def take_damage(self, damage):
        if damage > 0:
            self._health = max(0, self._health - damage)

    def heal(self, amount):
        if amount > 0:
            self._health = min(100, self._health + amount)

    def gain_experience(self, amount):
        if amount > 0:
            self.__experience += amount

    def add_item(self, item):
        if item not in self.inventory:
            self.inventory.append(item)

    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Здоровье: {self._health}")
        print(f"Опыт: {self.__experience}")
        print(f"Инвентарь: {self.inventory}")


class Pickaxe:
    def __init__(self, name, durability, enchantment):
        self.name = name
        self.durability = durability
        self.enchantment = enchantment


    @property
    def durability(self):
        return self.__durability

    @durability.setter
    def durability(self, value):
        if not isinstance(value, int):
            print("Ошибка: прочность должна быть целым числом.")
            return
        if 0 <= value <= 1561:
            self.__durability = value
        else:
            print(f"Ошибка: прочность должна быть в диапазоне от 0 до 1561. Текущее значение сохранено.")

    @property
    def enchantment(self):
        return self.__enchantment

    @enchantment.setter
    def enchantment(self, value):
        if not isinstance(value, int):
            print("Ошибка: уровень зачарования должен быть целым числом.")
            return
        if 0 <= value <= 5:
            self.__enchantment = value
        else:
            print(f"Ошибка: уровень зачарования должен быть в диапазоне от 0 до 5. Текущее значение сохранено.")


    def mine(self):
        if self.__durability == 0:
            print("Кирка сломана!")
            return
        self.__durability -= 1

    def show_info(self):
        print(f"Название: {self.name}")
        print(f"Прочность: {self.__durability}")
        print(f"Уровень зачарования «Эффективность»: {self.__enchantment}")


class LegoSet:
    def __init__(self, name, pieces, built):
        self.name = name
        self.pieces = pieces
        self.built = built


    @property
    def pieces(self):
        return self.__pieces

    @pieces.setter
    def pieces(self, value):
        if not isinstance(value, int):
            print("Ошибка: количество деталей должно быть целым числом.")
            return
        if value <= 0:
            print("Ошибка: общее количество деталей должно быть больше 0.")
            return

        if hasattr(self, '_LegoSet__built') and value < self.__built:
            print(f"Ошибка: нельзя уменьшить общее количество деталей ({value}) ниже уже собранного ({self.__built}).")
            return
        self.__pieces = value

    @property
    def built(self):
        return self.__built

    @built.setter
    def built(self, value):
        if not isinstance(value, int):
            print("Ошибка: количество собранных деталей должно быть целым числом.")
            return
        if value < 0:
            print("Ошибка: количество собранных деталей не может быть отрицательным.")
            return
        if hasattr(self, '_LegoSet__pieces') and value > self.__pieces:
            print(f"Ошибка: количество собранных деталей ({value}) не может превышать общее количество ({self.__pieces}).")
            return
        self.__built = value

    def build(self, amount):
        if not isinstance(amount, int) or amount < 0:
            print("Ошибка: количество добавляемых деталей должно быть неотрицательным целым числом.")
            return
        new_built = self.__built + amount

        self.built = new_built

    def show_progress(self):
        if self.__pieces == 0:
            progress = 0.0
        else:
            progress = (self.__built / self.__pieces) * 100
        print(f"{self.name}: прогресс сборки — {progress:.1f}%")


class BrawlAccount:
    game = "Brawl Stars"
    number_of_users = 0
    def __init__(self,name,money):
        self.name = name
        BrawlAccount.number_of_users += 1
        self.__money = money


    @property
    def ysdfyh(self):
        return self.__money


    def get_balance(self,m):
        if m < 0:
            print("нельзя класть отрицательное значение")
            return" "
        if not isinstance(m,int):
            print("добавлять можно только цифру или число")
        self.__money += m


    def withdraw_money(self,o):
        if o < 0:
            print("нельзя снимать отрицательное значение")
            return" "
        if self.__money - o < 0:
            print("недостаточно средств")
            return" "
        self.__money -= o


    @classmethod
    def show_total(cls):
        print(f"В игре {cls.game} {cls.number_of_users} игроков")


class CloneFactory:
    factory_name = "Камино"
    clones_created = 500
    commander_name = "Коди"

    @classmethod
    def show_factory_info(cls):
        print(f"Фабрика: {cls.factory_name}")
        print(f"Создано клонов: {cls.clones_created}")
        print(f"Командир: {cls.commander_name}")

    @classmethod
    def create_batch(cls, amount):
        if amount > 0:
            cls.clones_created += amount

    @classmethod
    def change_commander(cls, new_commander):
        cls.commander_name = new_commander


class Droid:
    def __init__(self, name, model, energy):
        if not 0 <= energy <= 100:
            raise ValueError("Энергия должна быть в диапазоне от 0 до 100")
        self.name = name
        self.model = model
        self.energy = energy

    @classmethod
    def from_string(cls, data):
        name, model, energy = data.split(";")
        return cls(name, model, int(energy))

    @classmethod
    def beginner_droid(cls, name):
        return cls(name, "учебный", 50)

    @staticmethod
    def check_energy(energy):
        if energy < 30:
            return "Низкий заряд"
        elif energy <= 70:
            return "Нормальный заряд"
        else:
            return "Высокий заряд"

    def __str__(self):
        return f"Дроид {self.name} | Модель: {self.model} | Энергия: {self.energy}"


class Coordinates:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z


    def __eq__(self, other):
        return self.x  == other.x and self.y == other.y and self.z == other.z


    def __add__(self, other):
        return Coordinates(self.x + other.x, self.y + other.y, self.z + other.z)


    def __str__(self):
        return f"x: {self.x}, y: {self.y}, z: {self.z}"

class Playlist:
    def __init__(self):
        self.songs = []


    def add_song(self):
        self.songs.append(input("Введите песню которую хотите добавить: "))


    def __len__(self):
        return len(self.songs)


class Spaceship:
    def __init__(self, name:str, crew:list, fuel:int=100):
        self.name = name
        self.crew = crew
        self.fuel = fuel

    @property
    def fuel(self):
        return self.__fuel

    @fuel.setter
    def fuel(self, value):
        if 0 <= value <= 100:
            self.__fuel = value
        return

    def add_crew(self, member):
        if member not in self.crew:
            self.crew.append(member)

    def remove_crew(self, member):
        if member in self.crew:
            self.crew.remove(member)

    def fly(self, distance):
        fuel_needed = distance / 10 * 5
        if fuel_needed > self.fuel:
            print("Недостаточно топлива для полёта!")
            return
        self.fuel -= fuel_needed

    def __len__(self):
        return len(self.crew)

    def __str__(self):
        return f"Корабль: {self.name} | Экипаж: {len(self.crew)} | Топливо: {self.fuel}"

    def __eq__(self, other):
        return len(self.crew) == len(other.crew) and self.fuel == other.fuel

    @classmethod
    def empty_ship(cls, name):
        return cls(name, crew=[], fuel=100)


class CardCollection:
    def __init__(self, owner, cards):
        self.owner = owner
        self.cards = cards

    def add_card(self, card):
        if card not in self.cards:
            self.cards.append(card)

    def remove_card(self, card):
        if card in self.cards:
            self.cards.remove(card)

    def has_card(self, card):
        return card in self.cards

    def __len__(self):
        return len(self.cards)

    def __str__(self):
        return f"Владелец: {self.owner} | Карточек: {len(self.cards)} | {self.cards}"

    def __eq__(self, other):
        return len(self.cards) == len(other.cards)

    def __add__(self, other):
        merged = []
        for card in self.cards + other.cards:
            if card not in merged:
                merged.append(card)
        return CardCollection("Общая коллекция", merged)

    @staticmethod
    def valid_card_name(name):
        return len(name) >= 3


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary


    def show_info(self):
        print(self.name,self.salary)


class Manager(Employee):
    def hold_meeting(self):
        print(self.name, "проводит встречу")


class Developer(Employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language = language


    def write_code(self):
        print(self.name, "пишет код на языке программирования", self.language)





class Animal:
    def __init__(self,name):
        self.name = name


    def speak(self):
        print(self.name, "издаёт звук")

class Cat(Animal):
    def speak(self):
        print(self.name, "Мяяяяяяяяяяяу")


class Dog(Animal):
    def speak(self):
        print(self.name, "Гав гав")


class Hero:
    def __init__(self, name: str, health: int, max_health: int, power: int) -> None:
        self.name: str = name
        self.max_health: int = max_health
        self.power: int = power
        self.__health: int = health

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value: int):
        if value < 0:
            self.__health = 0
        elif value > self.max_health:
            self.__health = self.max_health
        else:
            self.__health = value

    def attack(self) -> int:
        return self.power

    def take_damage(self, damage: int):
        self.health -= damage

    def heal(self, amount: int):
        if self.health == 0:
            print(f"{self.name} побеждён — лечить нельзя!")
            return
        self.health += amount

    def is_alive(self):
        return self.health > 0

    def hit(self, target: "Hero"):
        if not self.is_alive():
            print(f"{self.name} побеждён и не может атаковать!")
            return
        damage: int = self.attack()
        target.take_damage(damage)

    def show_info(self):
        print(self)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Здоровье: {self.health} / {self.max_health}\n"
                f"Сила: {self.power}")


class Mage(Hero):
    def __init__(self, name: str, health: int, max_health: int, power: int,mana: int, max_mana: int):
        super().__init__(name, health, max_health, power)
        self.max_mana: int = max_mana
        self.__mana: int = mana

    @property
    def mana(self):
        return self.__mana

    @mana.setter
    def mana(self, value: int):
        if value < 0:
            self.__mana = 0
        elif value > self.max_mana:
            self.__mana = self.max_mana
        else:
            self.__mana = value

    def cast_spell(self):
        if self.mana < 25:
            print("Недостаточно маны")
            return 0
        self.mana -= 25
        return self.power * 2

    def restore_mana(self, amount: int):
        self.mana += amount

    def attack(self):
        return self.power // 2

    def __str__(self):
        return super().__str__() + f"\nМана: {self.mana} / {self.max_mana}"


class Warrior(Hero):
    def __init__(self, name: str, health: int, max_health: int, power: int,armor: int):
        super().__init__(name, health, max_health, power)
        self.armor: int = armor
        self.__rage: int = 0

    @property
    def rage(self):
        return self.__rage

    @rage.setter
    def rage(self, value: int):
        if value < 0:
            self.__rage = 0
        elif value > 100:
            self.__rage = 100
        else:
            self.__rage = value

    def take_damage(self, damage: int):
        real_damage: int = damage - self.armor
        if real_damage < 0:
            real_damage = 0
        self.health -= real_damage
        self.rage += 10

    def attack(self):
        damage: int = self.power + self.rage // 5
        self.rage -= 10
        return damage

    def power_attack(self):
        if self.rage < 30:
            return 0
        damage: int = self.power * 2
        self.rage -= 30
        return damage

    def __str__(self):
        return super().__str__()+ f"\nБроня: {self.armor}\nЯрость: {self.rage}"



def find_two(numbers: list, target: int):
    seen = {}
    for i, number in enumerate(numbers):
        need = target - number
        if need in seen:
            return [seen[need], i]
        seen[number] = i


class Parent:
    def __init__(self,y):
        self.__y = y


class Chile(Parent):
    @property
    def show_info(self):
        return self.__y


class Dog2:
    def speak(self):
        print("гав")


class Cat2:
    def speak(self):
        print("мяу")


class Cow:
    def speak(self):
        print("му")


class FileLogger:
    def log(self,message):
        print("Запись в файл:", message)


class ConsoleLogger:
    def log(self,message):
        print("Консоль:", message)


def save_message(logger,message):
    logger.log(message)


class Robot:
    def __init__(self, name: str, pieces: int, energy: int):
        self.name = name
        self.pieces = pieces
        self.energy = energy  # сработает сеттер с проверкой инварианта
        self.completed_tasks = 0

    @property
    def energy(self):
        return self.__energy

    @energy.setter
    def energy(self, value):
        if value < 0:
            self.__energy = 0
        elif value > 100:
            self.__energy = 100
        else:
            self.__energy = value

    def work(self) -> str:
        self.energy -= 10
        self.completed_tasks += 1
        return f"{self.name} выполнил задание"

    def charge(self, amount):
        self.energy += amount

    def __str__(self):
        return f"{self.name} | Энергия: {self.energy} | Заданий: {self.completed_tasks}"

    def __len__(self):
        return self.pieces

    def __eq__(self, other):
        return self.pieces == other.pieces

    @staticmethod
    def calculate_build_time(pieces, speed):
        if pieces <= 0 or speed <= 0:
            return None
        return pieces / speed

    def __add__(self, other):
        return Robot(f"{self.name}+{other.name}",
                self.pieces + other.pieces,
            (self.energy + other.energy) / 2)



class BuilderRobot(Robot):
    def __init__(self, name, pieces, energy, building_speed):
        super().__init__(name, pieces, energy)
        self.building_speed = building_speed

    def work(self):
        if self.energy < 20:
            return "Недостаточно энергии"
        self.energy -= 20
        self.completed_tasks += 1
        return f"Установлено деталей: {self.building_speed}"


class ExplorerRobot(Robot):
    def __init__(self, name, pieces, energy):
        super().__init__(name, pieces, energy)
        self.distance = 0

    def work(self):
        if self.energy < 15:
            return "Недостаточно энергии"
        self.energy -= 15
        self.completed_tasks += 1
        self.distance += 50
        return f"Пройдено всего: {self.distance} м"


class CargoRobot(Robot):
    def __init__(self, name, pieces, energy, capacity):
        super().__init__(name, pieces, energy)
        self.capacity = capacity

    def work(self):
        if self.energy < 25:
            return "Недостаточно энергии"
        self.energy -= 25
        self.completed_tasks += 1
        return f"Перевезено деталей: {self.capacity}"


def start_work(robots, rounds):
    for round_num in range(1, rounds + 1):
        print(f"Раунд {round_num}:")
        for robot in robots:
            print(f"{robot.name}: {robot.work()}")


class CoffeeCar:
    def _heat_water(self):
        print("нагреваем воду")


    def _prepare_coffee(self):
        print("готовим кофе")


    def make_coffee(self):
        self._heat_water()
        self._prepare_coffee()


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self,a,b):
        self.a = a
        self.b = b


    def area(self):
        return self.a * self.b


class Circle(Shape):
    def __init__(self,r):
        self.r = r


    def area(self):
        return pi * (self.r ** 2)


class Resource(ABC):
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    @abstractmethod
    def smelt(self):
        pass

    @abstractmethod
    def get_smelt_time(self):
        pass

    def __str__(self):
        return f"{self.name}: {self.amount} шт."

class IronOre(Resource):
    def smelt(self):
        return f"Получено железных слитков: {self.amount}"

    def get_smelt_time(self):
        return self.amount * 10

class Sand(Resource):
    def smelt(self):
        return f"Получено блоков стекла: {self.amount}"

    def get_smelt_time(self):
        return self.amount * 5

class GoldOre(Resource):
    def smelt(self):
        return f"Получено золотых слитков: {self.amount}"

    def get_smelt_time(self):
        return self.amount * 15


def start_smelting(resources):
    total_time = 0
    for resource in resources:
        print(resource)
        smelt_result = resource.smelt()
        print(smelt_result)
        time_taken = resource.get_smelt_time()
        print(f"Время: {time_taken} сек.\n")
        total_time += time_taken
    return total_time


class Engine:
    def __init__(self,power):
        self.power = power


    def start(self):
        print("двигатель запущен",self.power)


class Car:
    def __init__(self,brand,engine):
        self.brand = brand
        self.engine = engine


    def start(self):
        print("запускаем автомобиль",self.brand)
        self.engine.start()


class Printer:
    def start(self):
        print("принтер запущен")


    def print_document(self):
        print("печатаем документы")


class Scaner:
    def start(self):
        print("сканер запущен")


    def scan_document(self):
        print("сканируем документы")


class Device(Scaner,Printer):
    pass


class A:
    def hello(self):
        print("A")


class B(A):
    def hello(self):
        print("B")
        super().hello()


class C(B):
    def hello(self):
        print("C")
        super().hello()


class Point:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z


    def __repr__(self):
        return f"x = {self.x},y = {self.y},z = {self.z}"

@dataclass
class Point_MINECRAFT:
    x:int
    y:int
    z:int


if __name__ == '__main__':
    c = C()
    c.hello()
    print(C.mro())