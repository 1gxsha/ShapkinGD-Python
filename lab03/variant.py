progress = int(input("Сколько процентов книги прочитано? "))

if not 0 <= progress <= 100:
    print("Ошибка диапазона")
elif progress >= 90:
    print("Почти готово")
elif progress >= 10:
    print("Чтение")
else:
    print("Начало")
