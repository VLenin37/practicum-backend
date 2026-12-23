# Вместо многоточия укажите параметры num, leng и wid.
# Параметру wid присвойте значение по умолчанию.
def check_pool_capacity(num, leng, wid=None):
    # Проверьте параметр num на отрицательное значение.
    if num < 0:
        num = -num
    # Проверьте параметр leng на отрицательное значение.
    if leng < 0:
        leng = -leng
    # Проверьте значение параметра wid.
    if wid is None:
        wid = leng
    elif wid < 0:
        wid = -wid

    # Вычислите площадь бассейна и проверьте,
    # помещаются ли в бассейне все люди из очереди.
    area = leng * wid
    if area == 0:
        return False
    return (num / area) <= 2


# Функция, которая принимает на вход True или False
# и печатает текстовое сообщение.
def show_result(is_ok):
    if is_ok:
        print('Все люди из очереди поместятся в бассейн.')
    else:
        print('Люди из очереди не поместятся в бассейн.')


is_capacity_ok = check_pool_capacity(4, 2)
show_result(is_capacity_ok)

is_capacity_ok = check_pool_capacity(25, 5, 2)
show_result(is_capacity_ok)
