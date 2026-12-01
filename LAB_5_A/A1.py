text = input("Введите текст\n")
if '(' in text or ')' in text :
    while True:
        position_left = text.find('(')
        position_right = text.find(')')
        
        text = text.replace(text[position_left:position_right + 1], '')
        if not ('(' in text or ')' in text):   
            break
print(text)