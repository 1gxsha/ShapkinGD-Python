def word_counts(text):
    counts = {}
    for word in text.lower().split():
        cleaned = word.strip(".,!?;:")
        if cleaned:
            counts[cleaned] = counts.get(cleaned, 0) + 1
    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    return [record["title"] for record in records if record["category"] == category]


def ranked_totals(records):
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))


def main():
    print("Частоты слов")
    text = input("Введите текст: ")
    print_word_counts(word_counts(text))

    print("\nУчебные интересы")
    first = input("Темы первого студента через пробел: ").split()
    second = input("Темы второго студента через пробел: ").split()
    print(f"Общие темы: {common_topics(first, second)}")
    print(f"Все темы: {all_topics(first, second)}")

    print("\nЗапись и пара")
    lesson = {"title": "Python", "hours": 4}
    lesson["hours"] = 6
    lesson["completed"] = False
    pair = (lesson["title"], lesson["hours"])
    title, hours = pair
    print(f"Запись: {lesson}")
    print(f"Пара: {title}, {hours}")

    print("\nНастольные игры")
    records = [
        {"title": "Каркассон", "category": "семейная", "amount": 4},
        {"title": "Диксит", "category": "ассоциации", "amount": 6},
        {"title": "Азул", "category": "семейная", "amount": 3},
        {"title": "Кодовые имена", "category": "командная", "amount": 8},
        {"title": "Декодер", "category": "командная", "amount": 6},
    ]
    totals = totals_by_category(records)
    for category in sorted(totals):
        print(f"{category}: {totals[category]} игроков")
    category = input("Категория игры: ").strip()
    print(f"Игры в категории: {titles_in_category(records, category)}")
    print(f"Категории по числу игроков: {ranked_totals(records)}")


if __name__ == "__main__":
    main()
