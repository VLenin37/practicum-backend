from random import randint as rnd


def get_dumplings_recommendation(min_count, max_count):
    return rnd(min_count, max_count)


print(
    'Оптимальным количеством пельменей на сегодня будет',
    get_dumplings_recommendation(25, 30),
)
