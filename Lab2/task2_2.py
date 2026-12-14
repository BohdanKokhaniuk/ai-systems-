numbers = []

for i in range(8):
    number = int(input(f"Введіть число {i + 1}: "))
    numbers.append(number)

print("\nПочатковий список:", numbers)
print("Довжина списку:", len(numbers))
print("Сума елементів:", sum(numbers))
print("Мінімальне значення:", min(numbers))
print("Максимальне значення:", max(numbers))

print("\nПерший елемент:", numbers[0])
print("Останній елемент:", numbers[-1])
print("Перші три елементи:", numbers[:3])
print("Останні три елементи:", numbers[-3:])
sorted_numbers = sorted(numbers)

print("\nВідсортований список:", sorted_numbers)
print("Початковий список після сортування:", numbers)
unique_numbers = list(set(numbers))

print("Список без дублікатів:", unique_numbers)
average = sum(numbers) / len(numbers)

print("\nСереднє арифметичне:", average)
above_average = [x for x in numbers if x > average]

print("Числа більші за середнє:", above_average)
