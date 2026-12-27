# Количество корзин с овощами, шт.
baskets = 462
# Средний вес овощей в одной корзине, кг.
average_weight = 25
# Стоимость одного килограмма урожая, в монетах.
price_per_kg = 175


def calc(baskets, average_weight, price_per_kg):
    total_weight = baskets * average_weight
    total_cost = total_weight * price_per_kg
    return total_weight, total_cost


total_weight, total_cost = calc(baskets, average_weight, price_per_kg)

print(
    f'Общий вес урожая: {total_weight} кг. '
    f'Оценённая стоимость урожая: {total_cost}.'
)
