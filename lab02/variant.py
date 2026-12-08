seedlings = int(input("Всего саженцев: "))
row_size = int(input("Саженцев в одном ряду: "))

full_rows = seedlings // row_size
leftover = seedlings % row_size
rows_needed = (seedlings + row_size - 1) // row_size

print("Полные ряды:", full_rows)
print("Саженцы в неполном ряду:", leftover)
print("Всего рядов:", rows_needed)
