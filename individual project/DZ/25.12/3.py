a = {}
while True:
    print("Меню")
    print("1. Добавить товар")
    print("2. Удалить товар")
    print("3. Изменить цену товара")
    print("4. Общая стоимость склада")
    print("5. Товары с количеством меньше заданного")
    print("0. Выход")
    choice = input("Выберите действие: ")
    if choice == "1":
        name = input("Название товара: ")
        count = int(input("Количество: "))
        price = int(input("Цена: "))
        if name in a:
            old_count = a[name]
            old_price = a[name]
            a[name] = (old_count + count, price)
            print(f"Товар {name} обновлён Новое количество: {old_count + count}")
        else:
            a[name] = (count, price)
            print(f"Товар {name} добавлен")     
    elif choice == "2":
        name = input("Название товара для удаления: ")
        if name in a:
            del a[name]
            print(f"Товар {name} удалён")
        else:
            print("Такого товара нет")  
    elif choice == "3":
        name = input("Название товара: ")
        if name in a:
            new_price = int(input("Новая цена: "))
            count = a[name]
            b = a[name]
            a[name] = (count, new_price)
            print(f"Цена товара {name} изменена на {new_price}")
        else:
            print("Такого товара нет")     
    elif choice == "4":
        result = 0
        for count, price in a.values():
            result += count * price
        print(f"Общая стоимость: {result}")
    elif choice == "5":
        number = int(input("Введите число: "))
        for name, (count, price) in a.items():
            if count < number:
                print(f"{name}: {count} шт, цена {price}")  
    elif choice == "0":
        print("Выход из программы.")
        break
    else:
        print("Нет")