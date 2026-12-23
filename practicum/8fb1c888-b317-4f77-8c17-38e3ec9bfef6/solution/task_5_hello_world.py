# Эта функция должна возвращать cтроку "Hello"
def say_hello():
    return 'Hello'


# Эта функция должна возвращать строку "World!" (с восклицательным знаком).
def say_world():
    return 'World!'


# В переменной result должна быть фраза Hello, World!
# А функция print() должна вывести эту фразу на экран.
hello_text = say_hello()
world_text = say_world()
result = hello_text + ', ' + world_text
print(result)
