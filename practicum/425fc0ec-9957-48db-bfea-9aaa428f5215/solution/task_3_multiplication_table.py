def print_multiplication_table():
    for first in range(1, 10):
        for second in range(1, 10):
            print(f'{first} * {second} = {first * second}')
        print('----------')


print_multiplication_table()
