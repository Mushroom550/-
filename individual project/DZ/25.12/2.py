op_count = 0
max_op = 5
while op_count < max_op:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    op = input("Введите операцию (+, -, *, /): ")
    if op == '+':
        result = num1 + num2
        print(f"Результат: {result}")
    elif op == '-':
        result = num1 - num2
        print(f"Результат: {result}")
    elif op == '*':
        result = num1 * num2
        print(f"Результат: {result}")
    elif op == '/':
        if num2 == 0:
            print("деление на ноль")
        else:
            result = num1 / num2
            print(f"Результат: {result}")
    else:
        print("неизвестная операция")
        continue
    op_count += 1
    if op_count == max_op:
        print("Достигнут лимит")
        break

    answer = input("Продолжить? (да/нет): ")
    if answer == "нет":
        print("Программа завершена")
        break
    else:
        print("Нет такого")
        break
















