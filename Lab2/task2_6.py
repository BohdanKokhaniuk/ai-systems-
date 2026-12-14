from collections import Counter
print("Введіть текст (мінімум 5 речень).")
print("Для завершення введення натисніть Enter на порожньому рядку.")

lines = []

while True:
    line = input()

    if line == "":
        break

    lines.append(line)

text = " ".join(lines)
sentences = [
    s for s in text.replace("!", ".").replace("?", ".").split(".")
    if s.strip()
]
words = text.split()
clean_words = [
    word.strip(".,!?;:").lower()
    for word in words
]

clean_words = [word for word in clean_words if word]

print("\nАНАЛІЗ ТЕКСТУ")

print("Кількість символів із пробілами:", len(text))
print("Кількість символів без пробілів:", len(text.replace(" ", "")))

print("Кількість слів:", len(words))
print("Кількість речень:", len(sentences))
unique_words = set(clean_words)

print("Кількість унікальних слів:", len(unique_words))
frequency = Counter(clean_words)

print("\nТоп-5 найуживаніших слів:")

for word, count in frequency.most_common(5):
    print(word, "-", count)
if clean_words:
    longest = max(clean_words, key=len)
    print("\nНайдовше слово:", longest)

if frequency:
    most_common = frequency.most_common(1)[0]
    print("Найчастіше слово:", most_common[0])
    print("Кількість входжень:", most_common[1])

palindromes = [
    word for word in clean_words
    if len(word) > 1 and word == word[::-1]
]

print("\nКількість слів-паліндромів:", len(palindromes))
print("Паліндроми:", palindromes)
print("\nРезюме тексту:")

if len(text) > 80:
    print(text[:80] + "...")
else:
    print(text)
print("\nАНАЛІЗ ОЦІНОК СТУДЕНТІВ")

print("Вводьте дані у форматі Прізвище:оцінка.")
print("Для завершення введіть порожній рядок.")

students = []
while True:
    record = input()

    if record == "":
        break

    parts = record.split(":")

    if len(parts) == 2:
        name = parts[0].strip()
        score = float(parts[1])

        students.append((name, score))
    else:
        print("Неправильний формат! Спробуйте ще раз.")

if students:
    rating = sorted(
        students,
        key=lambda student: student[1],
        reverse=True
    )
    print("\nВідсортований рейтинг:")

    for name, score in rating:
        print(f"{name}: {score}")

    average = sum(
        student[1] for student in students
    ) / len(students)

    print("\nСередня оцінка:", round(average, 2))
    above = len([
        student for student in students
        if student[1] > average
    ])

    below = len([
        student for student in students
        if student[1] < average
    ])

    print("Вище середнього:", above)
    print("Нижче середнього:", below)

    report = [
        f"Кількість студентів: {len(students)}",
        f"Середній бал: {average:.2f}",
        f"Вище середнього: {above}",
        f"Нижче середнього: {below}"
    ]

    print("\nФінальний звіт:")
    print(" | ".join(report))

else:
    print("Дані про студентів не введені.")

