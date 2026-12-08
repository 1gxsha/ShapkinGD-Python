first = int(input("Первое число: "))
second = int(input("Второе число: "))
third = int(input("Третье число: "))

smallest = first
if second < smallest:
    smallest = second
if third < smallest:
    smallest = third

print(smallest)
