from random import randint

# Начальная температура чая
current_temperature = 85

while current_temperature > 60:
    cooling = randint(1, 3)
    current_temperature -= cooling
    print('Прошла минута.')
    print(f'Чай остыл ещё на {cooling} °C. Текущая температура: {current_temperature} °C')

print('Время пить чай!')
