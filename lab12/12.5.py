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
