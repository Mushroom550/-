def proizvrange(start, end):
    if start>end:
        start,end = end, start

    result = 1
    for i in range(start, end+1):
        result *=i
    return result
print(proizvrange(2,5))
print(proizvrange(5,2))
