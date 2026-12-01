import re
text = input("Введите текст\n")

sentences = re.split(r'(?<=[.?!])\s+', text)

for sentence in sentences:
    print(sentence)