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