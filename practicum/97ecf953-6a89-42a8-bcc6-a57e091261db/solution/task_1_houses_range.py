houses_count = 7
step = 2
start = 2
end = start + houses_count * step
houses = range(start, end, step)

print('Номера домов по чётной стороне:', list(houses))
