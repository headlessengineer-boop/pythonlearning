# my_string = input("Insert your text")

# letter = input("What letter")

# after = int(input("After what symbol/letter in your text it should count"))

# stop = int(input("Maximum symbol?"))

# count = my_string.count(letter, after, stop)
# print(count)




# # strip removes some things I guess


# --------------------------------------------------
# |  №  |Товар               | Кількість|  Вартість|
# --------------------------------------------------
# |  0  |Апельсин            |         6|        15|
# |  1  |Лимон               |         8|       367|
# |  2  |Картопля            |        10|        80|
# --------------------------------------------------





delimeter = "-" * 50
template = "|{:^5}|{:<20}|{:>10}|{:>10}|"


products = [
    ["Апельсин", 6, 15],
    ["Лимон", 8, 367],
    ["Картопля", 10, 80]
]

head = ["№", "Товар", "Кількість", "Вартість"]
print(delimeter)
print(template.format(*head))
print(delimeter)


for i, product in enumerate(products):
    print(template.format(i, *product))

print(delimeter)