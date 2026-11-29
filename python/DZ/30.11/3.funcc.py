count = 0
for num in range(100, 10000):
    if num < 1000:
        a = num // 100
        b = (num // 10) % 10
        c = num % 10
        if a != b and a != c and b != c:
            count += 1
    else:
        a = num // 1000
        b = (num // 100) % 10
        c = (num // 10) % 10
        d = num % 10
        if a != b and a != c and a != d and b != c and b != d and c != d:
            count += 1

print(f"Количество чисел: {count}")
