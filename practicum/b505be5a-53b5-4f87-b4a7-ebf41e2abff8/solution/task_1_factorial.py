"""Задание 1 урока «Модули в Python».

Импортирует функцию факториала из math и генератор случайных целых чисел
из random под псевдонимами, вычисляет факториал случайного числа от 1 до 10
и печатает результат в требуемом формате.
"""

from math import factorial as fact
from random import randint as rnd


value = rnd(1, 10)
result = fact(value)
print("Факториал", value, "равен", result)
