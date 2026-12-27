def planting_plan(rows):
    start = 2
    step = 2
    end = start + step * rows
    row_positions = range(start, end, step)
    return list(row_positions)


print(planting_plan(4))
