"""
    source 12.2.py

    *12.2 ( Подсчет символов, слов и строк в файле ) Напишите программу, которая
будет подсчитывать количество символов, слов и строк в файле. Слова разделяются
символом пробел. Ваша программа должна предложить пользователю ввести имя
файла.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

filename = input("Enter a filename: ")

infile = open(filename, "r")
text = infile.read()

count_chr = len(text)
count_word = text.count(' ')
count_row = text.count('\n') + 1

print(count_chr,'characters')
print(count_word,'words')
print(count_row,'rows')