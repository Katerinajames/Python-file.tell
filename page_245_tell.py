
with open("d.txt", "w") as f:
    f.write("Hello,there")

print("--------------------------")

with open("d.txt", "r") as f:
    text = f.read(3)
    print(text)
    print("---------------------")
    position = f.tell()
    print(position)
