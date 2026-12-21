"""Задание 1 урока «Пишем функции».

Функции получают длину и ширину прямоугольного огорода и возвращают
его площадь и периметр. В конце файла — демонстрационные вызовы из заготовки.
"""


def get_rectangle_area(length, width):
    result = length * width
    return result


def get_rectangle_perimeter(length, width):
    result = 2 * (length + width)
    return result


# Длина прямоугольника.
length = 5
# Ширина прямоугольника.
width = 10

print("Площадь:", get_rectangle_area(length, width))
print("Периметр:", get_rectangle_perimeter(length, width))
