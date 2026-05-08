"""
    source 13.2.py

    13.2 ( Подсчет вхождений чисел ) Напишите программу, которая считывает
неопределенное количество целых чисел и находит те, которые имеют наибольшее
количество вхождений. Например, если вы введете 2 3 40 3 5 4 –3 3 3 2 0 , чаще
всего будет встречаться цифра 3 . Введите все числа в одну строку. Если не одно, а
несколько чисел имеют наибольшее количество вхождений, следует сообщить обо
всех них. Например, поскольку 9 и 3 встречаются дважды в списке 9 30 3 9 3 2 4 ,
следует сообщить об обоих случаях.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""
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