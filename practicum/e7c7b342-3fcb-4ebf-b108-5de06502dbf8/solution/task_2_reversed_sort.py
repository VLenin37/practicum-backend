apple_tree_yields = (150, 210, 90, 120, 140, 190, 130, 150, 110, 200, 150)


def reversed_sort(tpl):
    return tuple(sorted(tpl, reverse=True))


result = reversed_sort(apple_tree_yields)

print(result[0])
print(result[1])
print(result[2])
