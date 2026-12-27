def get_selection(collection):
    ten_percent = int(len(collection) * 0.1)
    return collection[ten_percent:len(collection) - ten_percent]


heights = [140.1, 150.3, 155, 160.4, 162.7, 163, 168.9, 170, 179.1, 180]
selection = get_selection(heights)
print('Выборка:', selection)
