def just(с):
    if с < 2:
        return False

    for i in range(2, с):
        if с % i == 0:
            return False

    return True

print(just(6))
