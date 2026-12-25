import random
health = 80
gold = 0
steps = 0
while health > 0 and gold < 100:
    steps += 1
    print(f" Шаг {steps}")
    print(f"Здоровье: {health}, Золото: {gold}")
    print("1) Открыть сундук")
    print("2) Атаковать монстра")
    print("3) Отдохнуть")
    
    choice = input("Выберите действие (1-3): ")
    if choice == "1":
        change_gold = random.randint(10, 30)
        change_health = random.randint(-15, 0)
        gold += change_gold
        health += change_health
        print(f"Вы открыли сундук: {change_gold} золота, {change_health} здоровья.")
    elif choice == "2":
        change_health = random.randint(-30, -15)
        change_gold = random.randint(15, 40)
        health += change_health
        gold += change_gold
        print(f"Бой с монстром: {change_health} здоровья, {change_gold} золота.")
    elif choice == "3":
        change_health = random.randint(15, 30)
        health += change_health
        if health > 80:
            health = 80
        print(f"Вы отдохнули: {change_health} здоровья")
    else:
        print("Неверный выбор")

print("итог")
if health <= 0:
    print("поражение")
elif gold >= 100:
    print("победа")
print(f"шагов сделано: {steps}")