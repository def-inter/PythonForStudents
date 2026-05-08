"""
    source 13.5.py

    **12.5 ( Заменить текст ) Напишите программу, заменяющую текст в файле. Ваша
программа должна предложить пользователю ввести имя файла, старую строку и
новую строку.

    author Protasenya Yulian
    email nasamalashfreak@gmail.com
    version 2025.2.2(EAP) 18.09.2025
    group 10701325
"""

import random
import math
filename = input("Enter a filename: ")
old_string = input("Enter the old string to be replaced: ")
new_string = input("Enter the new string to replace the old string: ")
text = ''
try:
    with open(filename, 'r') as f:
        text = f.read()
        text_removed = text.replace(old_string,new_string)
        f.close()
    with open(filename,'w') as f:
        f.write(text_removed)
        f.close()
    print("Done")



except FileNotFoundError:
    print("This file doesn't exist")
