squares = [x ** 2 for x in range(1, 21) if x % 2 != 0]

print("Квадрати непарних чисел:")
print(squares)
sentence = input("\nВведіть речення: ")

word_lengths = [
    len(word) for word in sentence.split()
    if len(word) > 3
]

print("Довжини слів більше 3 символів:")
print(word_lengths)

matrix = [
    [i * j for j in range(1, 6)]
    for i in range(1, 6)
]

print("\nТаблиця множення 5x5:")

for row in matrix:
    print(row)

flat = [x for row in matrix for x in row]
print("\nСплощений список:")
print(flat)

pairs = [
    (i, j)
    for i in range(1, 6)
    for j in range(1, 6)
    if i < j
]
print("\nПари чисел, де i < j:")
print(pairs)
