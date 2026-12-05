def palind(num):
    if num<0:
        return False
    orig=num
    revers=0
    while num > 0:
        dig=num % 10
        revers = revers * 10 + dig
        num //= 10
    return orig == revers
print(palind(123321))
print(palind(421987))
