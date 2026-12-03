x = "Testing you"


max_len = 0
longest = ""



y = x.split()


for word in y:
    count = len(word)
    if count >= max_len:
        max_len = count
        longest = word


print(longest)