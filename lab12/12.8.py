"""
    source 12.8.py

    12.8 ( Шифрование файлов ) Закодируйте файл, добавляя 5 к каждому байту в файле.
Напишите программу, которая предлагает пользователю ввести имя входного файла
и имя выходного файла и сохраняет зашифрованную версию входного файла в
выходной файл.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

def encrypt(filename: str):
    if not filename.endswith(".txt"):
        raise NameError(f"[{filename}] format doesnt support")

    with open(filename) as file:
        content = file.readlines()

    filename, ext = filename.split(".")
    with open(f"{filename}_encrypt.{ext}", mode="w") as file:
        for i in range(len(content)):
            newLine = ""
            line = content[i].strip()
            for j in range(len(line)):
                newLine += chr(ord(line[j]) + 5)

            content[i] = newLine

            if (i + 1) != len(content):
                file.write(content[i] + "\n")
            else:
                file.write(content[i])

try:
    filename = input("Enter filename: ")
    encrypt(filename)
except FileNotFoundError:
    print(f"File [{filename}] Not Found")
except Exception as e:
    print(f"An error occured: {e}")
else:
    print("Done")
