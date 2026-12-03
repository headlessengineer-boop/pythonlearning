x = input("Будь ласка, напишіть свое прізвище: ").lower()


letters = []
max_count = 0

# is_alpha -- letter


for ch in x:
    if ch.isalpha():
        letters.append(ch)


for ch in letters:
    count = letters.count(ch)
    if count > max_count:
        max_count = count
        most_common = ch


print(ch)