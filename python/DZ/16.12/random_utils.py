import random

def random_integer(a,b):
    return random.randint(a,b)

def random_lst(count, a, b):
    lst = []
    for i in range(count):
        lst.append(random.randint(a,b))
    return lst

def p_list(items):
    for i in range(len(items)):
        a = random.randint(0,len(items)-1)
        items[i], items[a] = items[a], items[i]
    return items