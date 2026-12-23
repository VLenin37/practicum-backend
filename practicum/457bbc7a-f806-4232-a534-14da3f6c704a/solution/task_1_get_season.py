def get_season(month_name):
    if month_name == 'декабрь':
        return 'зима'
    elif month_name == 'январь':
        return 'зима'
    elif month_name == 'февраль':
        return 'зима'
    elif month_name == 'март':
        return 'весна'
    elif month_name == 'апрель':
        return 'весна'
    elif month_name == 'май':
        return 'весна'
    elif month_name == 'июнь':
        return 'лето'
    elif month_name == 'июль':
        return 'лето'
    elif month_name == 'август':
        return 'лето'
    elif month_name == 'сентябрь':
        return 'осень'
    elif month_name == 'октябрь':
        return 'осень'
    elif month_name == 'ноябрь':
        return 'осень'
    else:
        return 'Ошибка в написании месяца!'


print(get_season('июнь'))
print(get_season('мартобрь'))
