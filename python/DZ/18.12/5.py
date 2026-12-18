dict = {"a":10, "b":25, "c":7}
maxx = "a"
for i in dict:
    if dict[i]>dict[maxx]:
        maxx = i
print(maxx)