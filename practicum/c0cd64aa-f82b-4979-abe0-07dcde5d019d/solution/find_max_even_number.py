def find_max_even_number(numbers: list[int]) -> int:
    """Вернуть максимальное чётное число из списка."""
    max_even_number = 0
    for number in numbers:
        if number % 2 == 0 and number > max_even_number:
            max_even_number = number
    return max_even_number


max_even = find_max_even_number([1, 2, 3, 4, 5])
print(f'Максимальное чётное число: {max_even}')
