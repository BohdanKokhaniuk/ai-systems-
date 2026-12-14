students = [
    ("Ружик", 4.5),
    ("Тарасюк", 3.9),
    ("Коханюк", 4.4),
    ("Шевченко", 4.8),
    ("Гавреленко", 6.5),
    ("Бондаренко", 4.0),
    ("Ткаченко", 2.6),
    ("Кравченко", 3.9)
]

by_score = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print("Сортування за середнім балом:")
for student in by_score:
    print(student[0], "-", student[1])

by_name = sorted(students, key=lambda student: student[0])

print("\nСортування за прізвищем:")
for student in by_name:
    print(student[0], "-", student[1])

best = max(students, key=lambda student: student[1])

print("\nНайвищий бал:")
print(best[0], "-", best[1])

worst = min(students, key=lambda student: student[1])

print("\nНайнижчий бал:")
print(worst[0], "-", worst[1])

successful = [
    student for student in students
    if student[1] >= 4.0
]

print("\nСтуденти з балом >= 4.0:")
for student in successful:
    print(student[0], "-", student[1])

average = sum(
    student[1] for student in students
) / len(students)

print("\nСередній бал групи:", round(average, 2))

surnames = [student[0] for student in students]

print("\nПрізвища студентів:")
print(", ".join(surnames))
