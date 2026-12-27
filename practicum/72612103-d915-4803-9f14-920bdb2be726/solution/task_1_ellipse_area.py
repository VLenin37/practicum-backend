from decimal import Decimal, getcontext
from math import pi

getcontext().prec = 10

pi = Decimal(str(pi))
long_axis = Decimal('2.5')
short_axis = Decimal('1.75')
depth = Decimal('0.35')


def get_ellipse_area(long_axis, short_axis):
    return pi * long_axis * short_axis


area = get_ellipse_area(long_axis, short_axis)
volume = area * depth

print(f'Площадь пруда: {area} кв.м.')
print(f'Количество воды для наполнения пруда: {volume} куб.м.')
