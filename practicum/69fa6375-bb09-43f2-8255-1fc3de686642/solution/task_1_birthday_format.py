from datetime import datetime

birthday = datetime(1955, 6, 8, 23, 20, 00)
birthday_day_and_month = datetime.strftime(birthday, '%d.%m')
print('День рождения:', birthday_day_and_month)
