text = input("Введіть будь-який рядок: ")

print("\nДовжина рядка:", len(text))

if len(text) > 0:
    print("Перший символ:", text[0])
    print("Останній символ:", text[-1])
else:
    print("Рядок порожній")

print("\nВерхній регістр:", text.upper())
print("Нижній регістр:", text.lower())
print("Кожне слово з великої літери:", text.title())

print("Рядок навпаки:", text[::-1])

letter = input("\nВведіть голосну літеру для пошуку: ")

print("Кількість входжень:", text.lower().count(letter.lower()))

start = input("\nВведіть підрядок для перевірки початку: ")
end = input("Введіть підрядок для перевірки кінця: ")

print("Починається з заданого підрядка:", text.startswith(start))
print("Закінчується заданим підрядком:", text.endswith(end))

# Заміна пробілів на символ _
print("\nРядок із заміненими пробілами:")
print(text.replace(" ", "_"))
