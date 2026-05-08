"""
    source 13.3.py

    13.3 ( Подсчет вхождений каждого ключевого слова ) Напишите программу, которая
считывает файл исходного кода Python и подсчитывает вхождение каждого
ключевого слова в файле. Ваша программа должна предложить пользователю
ввести имя файла исходного кода Python.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""
import keyword
keywords = set(keyword.kwlist)
file = input("Введите имя файла исходного кода Python: ").strip()


with open(file, 'r') as f:
    text = f.read()
for el in keywords:
    print(f"Key word '{el}' occurs in this code {text.count(el)} time(-s)")

