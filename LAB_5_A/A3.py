import re
text = input("Введите текст\n")

for word in text.split():
    if len(word) > 3 :
        later = word[0]
        result = later.capitalize()
        print(result, end='')
    else:
        print("   Вводимое слово слишком короткое   ", end='')