import random
import math
filename = input("Enter a filename: ")

try:
    with open(filename, 'r') as f:
        print("The file already exists")
        exit()
except FileNotFoundError:
    print("The file doesn't exist")
    numbers = []
    for i in range(100):
        numbers.append(random.randint(1, 100))


    with open(filename, 'w') as f:
        for i in range(len(numbers)):
            f.write(str(numbers[i]))
            if i < len(numbers) - 1:
                f.write(' ')

    print(f"File '{filename}' has been created")


    with open(filename, 'r') as f:
        content = f.read()

    numbers_from_file = list(map(int, content.split()))
    numbers_from_file.sort()

    print("Sorted numbers:")
    print(*numbers_from_file)