text = input("Введіть рядок: ")

if text:
    first_char = text[0]
    count = 0

    for char in text:
        if char == first_char:
            count += 1

    print("Літера " + str(first_char) + " зустрічається " + str(count) + " раз(и).")
else:
    print("Рядок порожній.")
