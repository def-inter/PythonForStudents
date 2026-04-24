

def decrypt(filename: str):
    if not filename.endswith(".txt"):
        raise NameError(f"[{filename}] format doesnt support")

    with open(filename) as file:
        content = file.readlines()

    filename, ext = filename.split(".")
    with open(f"{filename}_decrypt.{ext}", mode="w") as file:
        for i in range(len(content)):
            newLine = ""
            line = content[i].strip()
            for j in range(len(line)):
                newLine += chr(ord(line[j]) - 5)

            content[i] = newLine

            if (i + 1) != len(content):
                file.write(content[i] + "\n")
            else:
                file.write(content[i])

try:
    filename = input("Enter filename: ")
    decrypt(filename)
except FileNotFoundError:
    print(f"File [{filename}] Not Found")
except Exception as e:
    print(f"An error occured: {e}")
else:
    print("Done")
