def summ(a, b):
    c = 0
    for i in range(a, b + 1):
        c += i
    return c

print(summ(1, 5))
