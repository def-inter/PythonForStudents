filename = input("Enter a filename: ")

infile = open(filename, "r")
text = infile.read()

count_chr = len(text)
count_word = text.count(' ')
count_row = text.count('\n') + 1

print(count_chr,'characters')
print(count_word,'words')
print(count_row,'rows')