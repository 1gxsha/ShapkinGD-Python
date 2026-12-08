line = input("Текст: ")
matches = 0
for part in line.lower().split():
    word = part.strip(".,!?;:")
    if "р" in word:
        print(word)
        matches += 1

if not matches:
    print("Нет совпадений")
print("Количество:", matches)
