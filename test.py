with open("words.txt", "r") as file:
    lines = file.readlines()
print(lines)

words=[]
for line in lines:
    words.append(line.strip().lower())
print(words)