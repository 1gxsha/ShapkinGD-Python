values = list(map(int, input("Целые числа через пробел: ").split()))

if values:
    peak = max(values)
    indices = [index for index, value in enumerate(values) if value == peak]
    print(indices)
else:
    print("Нет данных")
