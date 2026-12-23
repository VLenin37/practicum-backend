# Вместо многоточия укажите необходимые параметры.
def count_tiles(dep, leng, wid=None):
    # Опишите условие для случая, когда ширина бассейна не указана.
    if wid is None:
        wid = leng

    # Посчитайте, сколько понадобится плиток для стенок и дна бассейна.
    short_sides = 2 * wid * dep
    long_sides = 2 * leng * dep
    bottom = leng * wid
    total = short_sides + long_sides + bottom

    # Верните результат работы функции.
    return total


total_tiles_1 = count_tiles(2, 2)
print('Потребуется плиток:', total_tiles_1)

total_tiles_2 = count_tiles(1, 2, 3)
print('Потребуется плиток:', total_tiles_2)

total_tiles_3 = count_tiles(2, 5, 3)
print('Потребуется плиток:', total_tiles_3)
