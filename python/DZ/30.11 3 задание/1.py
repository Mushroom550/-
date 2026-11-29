def  minidx(item):
    if not item:
        return None
    mini=0
    for i in range(1, len(item)):
        if item[i]<item[mini]:
            mini=i
    return mini
print(minidx([10, 5, 8, 2, 9]))
