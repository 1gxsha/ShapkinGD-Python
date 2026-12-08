values = list(map(int, input("Введите числа через пробел: ").split()))
selection = [value for value in values if value % 3 != 0]

print("Выборка:", selection)
print("Количество:", len(selection))
print("Сумма:", sum(selection))
print("Отсортированная копия:", sorted(selection))
