def is_palindrome(string):
    cleaned = string.lower().replace(' ', '')
    return cleaned == cleaned[::-1]


# Должно быть напечатано True:
print(is_palindrome('А роза упала на лапу Азора'))
# Должно быть напечатано False:
print(is_palindrome('Не палиндром'))
