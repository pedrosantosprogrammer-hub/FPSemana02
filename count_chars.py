phrase = input()

count = {}

for letter in phrase:
    if letter in count:
        count[letter] += 1
    else:
        count[letter] = 1

print(count)
