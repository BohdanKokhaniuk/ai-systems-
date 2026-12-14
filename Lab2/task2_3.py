sentence = input("Введіть речення: ")
words = sentence.split()

if len(words) > 0:

    print("\nСписок слів:", words)
    print("Кількість слів:", len(words))
    longest = max(words, key=len)
    shortest = min(words, key=len)

    print("Найдовше слово:", longest)
    print("Найкоротше слово:", shortest)
    sorted_words = sorted(words, key=str.lower)

    print("\nСлова за алфавітом:")
    print(", ".join(sorted_words))
    reversed_words = words[::-1]

    print("\nСлова у зворотному порядку:")
    print(" ".join(reversed_words))
    palindromes = [
        word for word in words
        if word.lower() == word.lower()[::-1]
    ]

    print("\nСлова-паліндроми:", palindromes)

else:
    print("Речення не містить слів.")
