import math

numbers = list(map(int, input("Enter numbers: ").split()))

dictionary = {}

for el in numbers:
    if el in dictionary:
        dictionary[el] += 1
    else:
        dictionary[el] = 1
count = 0
vector = list()
for key in dictionary:
    if dictionary[key] > count:
        count = dictionary[key]
        vector = list()
        vector.append(key)
    elif dictionary[key] == count:
        vector.append(key)
print("Most frequent numbers are:",*vector)