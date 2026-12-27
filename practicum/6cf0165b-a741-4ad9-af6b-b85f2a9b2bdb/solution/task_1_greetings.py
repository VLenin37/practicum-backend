people = ['Антон', 'Соня', 'Коля', 'Женя', 'Тоня', 'Стёпа']


def say_to_all(func, sequence):
    for item in sequence:
        func(item)


say_to_all(lambda name: print(f'Привет, {name}!'), people)
say_to_all(lambda name: print(f'До завтра, {name}!'), people)
