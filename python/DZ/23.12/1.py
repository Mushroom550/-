numbers = input("Введите числа: ").split()

lst =[]
for i in numbers:
    lst.append(int(i))

elements = set(lst)
print(elements)