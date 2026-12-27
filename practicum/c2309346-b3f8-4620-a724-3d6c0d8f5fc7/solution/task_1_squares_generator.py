# Список для тестирования.
numbers = [1, 3, 4, 6, 9, 11]
# Здесь напишите ваше генераторное выражение.
squared_numbers = (number ** 2 for number in numbers if number % 3 == 0)
# Распечатайте сумму квадратов.
print(sum(squared_numbers))
