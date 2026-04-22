import keyword
keywords = set(keyword.kwlist)
file = input("Введите имя файла исходного кода Python: ").strip()


with open(file, 'r') as f:
    text = f.read()
for el in keywords:
    print(f"Key word '{el}' occurs in this code {text.count(el)} time(-s)")

