import copy

data = [{"name": "Alex"}, {"age": 25}]
data_copy = copy.copy(data)
data_deep = copy.deepcopy(data)

data[0]["name"] = "Max"

print(data_copy[0]["name"])
print(data_deep[0]["name"])
