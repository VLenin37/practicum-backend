# Исходное количество секунд:
total_seconds = 424562

# Переведите количество секунд total_seconds в нужный формат.
days = total_seconds // 86400
hours = (total_seconds // 3600) % 24
minutes = (total_seconds // 60) % 60
seconds = total_seconds % 60

print(total_seconds, 'секунд - это')
print('Суток:', days)
print('Часов:', hours)
print('Минут:', minutes)
print('Секунд:', seconds)
