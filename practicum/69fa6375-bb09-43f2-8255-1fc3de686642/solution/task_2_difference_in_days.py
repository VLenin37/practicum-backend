from datetime import datetime


def get_difference_in_days(datetime_str_1, datetime_str_2):
    date_format = '%Y/%m/%d %H:%M:%S'
    first_date = datetime.strptime(datetime_str_1, date_format)
    second_date = datetime.strptime(datetime_str_2, date_format)
    difference = second_date - first_date
    return difference.days


difference = get_difference_in_days('2019/05/10 11:26:31', '2019/10/04 10:01:19')

print('От начала посевной до начала сбора урожая прошло', difference, 'дней.')
