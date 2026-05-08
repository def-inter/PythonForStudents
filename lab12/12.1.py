"""
    source 12.1.py

    **12.1 ( Удалить текст ) Напишите программу, которая удаляет все вхождения
указанной строки из текстового файла. Ваша программа должна предложить
пользователю ввести имя файла и строку, которую нужно удалить.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

filename = input("Enter a filename: ")
string = input("Enter the string to be removed: ")

infile = open(filename, "r")
text = infile.read()
text_removed = text.replace(string, "")
infile.close()


outfile = open(filename, "w")
outfile.write(text_removed)
outfile.close()

print("Done")