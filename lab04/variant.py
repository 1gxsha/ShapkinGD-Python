size = int(input("Сколько чисел будет введено? "))
count = 0
total = 0
for position in range(size):
    value = int(input(f"Число {position + 1}: "))
    if value % 3 != 0:
        count += 1
        total += value

print("Количество:", count)
print("Сумма:", total)
