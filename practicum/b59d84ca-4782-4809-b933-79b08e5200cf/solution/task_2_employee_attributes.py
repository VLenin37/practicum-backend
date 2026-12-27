class Employee:
    vacation_days = 28

    def __init__(self, first_name, second_name, gender):
        self.first_name = first_name
        self.second_name = second_name
        self.gender = gender


employee1 = Employee('Роберт', 'Крузо', 'м')
employee2 = Employee('Анна', 'Каренина', 'ж')

for employee in (employee1, employee2):
    print(
        f'Имя: {employee.first_name}, '
        f'Фамилия: {employee.second_name}, '
        f'Пол: {employee.gender}, '
        f'Отпускных дней в году: {employee.vacation_days}.'
    )
