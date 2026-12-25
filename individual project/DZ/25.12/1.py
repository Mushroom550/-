lines = []
for i in range(1,7):
    text = input("Введите строку:")
    lines.append(text)
result = 0
min_line = lines[0]
min_len = len(lines[0].replace(" ",""))
for t in lines:
    a = t.replace(" ","")
    l = len(a)
    result += l
    if l < min_len:
            min_len = l
            min_line = t
print("Всего символов без пробелов: ", result)
print("Самая короткая строка: ", min_line)
print("Строка в обратном порядке: ")
for i in reversed(lines):
    print(i)